from agent import Agent
from vi import (
    area_label, card_label, VI_TO_AREA, VI_TO_CARD,
    DECLINE, HERMIT_CARD_PUBLIC
)

import constants as C
import concurrency as R
from collections import defaultdict
from operator import add, sub


class Player:
    def __init__(self, user_id, socket_id, color, ai):
        self.user_id = user_id
        self.socket_id = socket_id
        self.color = color
        self.gc = None  # game context (abbreviated for convenience)
        self.state = C.PlayerState.Hidden
        self.character = None
        self.equipment = []
        self.damage = 0
        self.location = None
        self.special_active = False
        self.ai = ai
        self.agent = Agent()
        self.delexicalizations = dict()
        self.resetModifiers()

    def setCharacter(self, character):
        self.character = character

    def resetModifiers(self):
        self.modifiers = defaultdict(lambda: False)
        self.modifiers['attack_dice_type'] = {'four': True, 'six': True}

    def isAlive(self):
        return self.state != C.PlayerState.Dead

    def reveal(self):

        self.state = C.PlayerState.Revealed

        self.gc.update_h()

        display_data = {'type': 'reveal', 'player': self.dump()}
        self.gc.show_h(display_data)

    def takeTurn(self):

        self.gc.tell_h("Đến lượt của {}!", [self.user_id])

        if self.modifiers['guardian_angel']:
            self.gc.tell_h("Hiệu ứng {} của {} đã hết!",
                           ["Guardian Angel", self.user_id])
            del self.modifiers["guardian_angel"]

        R.reveal_lock.acquire()
        if self.ai and self.state == C.PlayerState.Hidden:
            if self.agent.choose_reveal(self, self.gc):
                self.state = C.PlayerState.Revealed  # Guard
                self.special_active = True  # Guard
                R.reveal_lock.release()
                self.reveal()
                self.character.special(self.gc, self, turn_pos='now')
                self.gc.update_h()
            else:
                R.reveal_lock.release()
        else:
            R.reveal_lock.release()

        if self.special_active:
            self.character.special(self.gc, self, turn_pos='start')

        def abortTurn():
            return self.gc.checkWinConditions(tell=False) or not self.isAlive()

        if abortTurn():
            return

        self.movementPhase()
        self.areaPhase()

        if abortTurn():
            return

        self.attackPhase()

        if abortTurn():
            return

        if self.special_active:
            self.character.special(self.gc, self, turn_pos='end')

    def movementPhase(self):

        # Sửa bug Mystic Compass: cho phép đổ 2 lần cả khi lần đầu ra 7, và cho chọn giữa 2 kết quả
        self.gc.tell_h("{} đang đổ xúc xắc di chuyển...", [self.user_id])
        roll_result = self.areaRoll()

        dst = None
        if self.hasEquipment("Mystic Compass"):
            self.gc.tell_h("{} của {} cho phép đổ thêm lần nữa!",
                           ["Mystic Compass", self.user_id])
            second_roll = self.areaRoll()

            if roll_result == second_roll:
                chosen_roll = roll_result
            else:
                def fmt_roll(r):
                    return "Chọn 7 (tự chọn khu)" if r == 7 else "Dùng {}".format(r)

                opt1 = fmt_roll(roll_result)
                opt2 = fmt_roll(second_roll)
                answer = self.gc.ask_h(
                    'yesno', {'options': [opt1, opt2]}, self.user_id
                )['value']
                chosen_roll = roll_result if answer == opt1 else second_roll

            if chosen_roll == 7:
                dst = self.chooseArea()
            else:
                dst = self.gc.getAreaFromRoll(chosen_roll)

        elif roll_result == 7:
            dst = self.chooseArea()
        else:
            dst = self.gc.getAreaFromRoll(roll_result)

        assert dst
        self.move(dst)
        self.gc.tell_h("{} di chuyển đến {}!", [self.user_id, dst.name])

    def areaPhase(self):

        data = {'options': [self.location.desc, DECLINE]}
        answer = self.gc.ask_h('yesno', data, self.user_id)['value']
        if answer != DECLINE:
            self.location.action(self.gc, self)
        else:
            self.gc.tell_h(
                '{} bỏ qua hành động khu vực.', [self.user_id])

    def attackPhase(self):

        self.gc.tell_h("{} đang quyết định có tấn công không...", [self.user_id])
        options = ["Tấn công người khác!"]
        if not self.hasEquipment("Cursed Sword Masamune"):
            options.append(DECLINE)

        answer = self.gc.ask_h(
            'yesno', {'options': options}, self.user_id)["value"]

        if answer != DECLINE:
            live_players = self.gc.getLivePlayers(lambda p: p.location)
            targets = [p for p in live_players if (
                p.location.zone == self.location.zone and p != self)]

            if self.hasEquipment("Handgun"):
                self.gc.tell_h("{} của {} đảo ngược tầm đánh!", [
                               "Handgun", self.user_id])
                targets = [p for p in live_players if (
                    p.location.zone != self.location.zone and p != self)]

            opts = [t.user_id for t in targets]
            if not self.hasEquipment("Cursed Sword Masamune") or not len(opts):
                opts.append(DECLINE)

            answer = self.gc.ask_h('select', {'options': opts}, self.user_id)
            answer = answer['value']

            if answer != DECLINE:

                target_name = answer
                target_Player = self.gc.getLivePlayers(
                    lambda x: x.user_id == target_name
                )[0]
                self.gc.tell_h(
                    "{} đang tấn công {}!",
                    [self.user_id, target_name]
                )

                roll_result = 0
                dice_type = self.modifiers['attack_dice_type']
                if self.hasEquipment("Cursed Sword Masamune"):
                    dice_type = {'four': True, 'six': False}
                    self.gc.tell_h(
                        "{} đổ xúc xắc 4 mặt vì cầm {}!",
                        [self.user_id, "Cursed Sword Masamune"]
                    )
                roll_result = self.rollDice(**dice_type, binop=sub)

                if self.hasEquipment("Machine Gun"):
                    self.gc.tell_h(
                        "{} của {} bắn trúng tất cả người trong tầm đánh!",
                        ["Machine Gun", self.user_id]
                    )
                else:
                    targets = [target_Player]

                for t in targets:
                    if self.modifiers['steal_for_damage']:
                        potential_damage = self.attack(
                            t,
                            roll_result,
                            dryrun=True
                        )
                        if potential_damage >= 2 and len(t.equipment):
                            data = {
                                'options': [
                                    "Cướp trang bị",
                                    "Gây {} sát thương".format(potential_damage)
                                ]
                            }
                            choose_steal = self.gc.ask_h(
                                'yesno', data, self.user_id
                            )['value'] == "Cướp trang bị"

                            if choose_steal:
                                desired_eq = self.chooseEquipment(t)
                                t.giveEquipment(self, desired_eq)
                                self.gc.tell_h(
                                    ("{} đã cướp {} của {} thay vì "
                                     "gây {} sát thương!"),
                                    [self.user_id, desired_eq.title, t.user_id,
                                     potential_damage]
                                )
                            else:
                                self.attack(t, roll_result)
                        else:
                            self.attack(t, roll_result)
                    else:
                        self.attack(t, roll_result)

            else:
                self.gc.tell_h("{} bỏ qua tấn công.", [self.user_id])
        else:
            self.gc.tell_h("{} bỏ qua tấn công.", [self.user_id])

    def drawCard(self, deck):

        drawn = deck.drawCard()
        is_hermit = drawn.color == C.CardType.Hermit
        public_title = drawn.title if not is_hermit else HERMIT_CARD_PUBLIC
        self.gc.tell_h("{} đã rút {}!", [self.user_id, public_title])
        display_data = drawn.dump()
        display_data['type'] = 'draw'
        if not is_hermit:
            self.gc.show_h(display_data)
        else:
            self.gc.show_h(display_data, self.socket_id)

        if drawn.is_equipment:
            self.gc.ask_h('confirm', {'options': [
                          "Thêm {} vào kho đồ".format(card_label(drawn.title))]},
                          self.user_id)
            self.gc.tell_h("{} đã thêm {} vào kho đồ!",
                           [self.user_id, public_title])
            self.equipment.append(drawn)
            self.gc.update_h()
        else:
            args = {'self': self, 'card': drawn}
            drawn.use(args)

    def areaRoll(self):

        valid = self.gc.getAreas()
        if self.location:
            valid.remove(self.location.name)

        roll = self.rollDice()
        while not (roll == 7 or self.gc.getAreaFromRoll(roll).name in valid):
            re = "Ra {} phải đổ lại vì {} đang ở {}..."
            self.gc.tell_h(re, [roll, self.user_id, self.location.name])
            roll = self.rollDice()

        return roll

    def rollDice(self, four=True, six=True, binop=add):

        assert four or six
        r4 = self.gc.die4.roll() if four else 0
        r6 = self.gc.die6.roll() if six else 0
        result = binop(max(r4, r6), min(r4, r6))

        prompt = 'Đổ xúc xắc!'
        if not six:
            prompt = 'Đổ xúc xắc 4 mặt!'
        elif not four:
            prompt = 'Đổ xúc xắc 6 mặt!'

        self.gc.ask_h('confirm', {'options': [prompt]}, self.user_id)
        self.gc.show_h({'type': 'roll', '4-sided': r4, '6-sided': r6})
        self.gc.tell_h("{} đổ được {}!", [self.user_id, result])
        return result

    def chooseArea(self):

        self.gc.tell_h("{} đang chọn khu vực...", [self.user_id])

        areas = self.gc.getAreas()
        if self.location:
            areas.remove(self.location.name)

        data = {'options': [area_label(name) for name in areas]}
        chosen_vi = self.gc.ask_h('select', data, self.user_id)['value']
        name = VI_TO_AREA.get(chosen_vi, chosen_vi)

        for z in self.gc.zones:
            for a in z.areas:
                if a.name == name:
                    return a

    def choosePlayer(self, include_self=False, filter_fn=(lambda x: True)):

        if not include_self:
            opts = [p for p in self.gc.getLivePlayers() if p != self]
        else:
            opts = self.gc.getLivePlayers()

        opts = list(filter(filter_fn, opts))

        if not len(opts):
            return None

        data = {'options': [p.user_id for p in opts]}

        self.gc.tell_h("{} đang chọn người chơi...", [self.user_id])
        target = self.gc.ask_h('select', data, self.user_id)['value']

        target_Player = [p for p in self.gc.getLivePlayers()
                         if p.user_id == target][0]
        self.gc.tell_h("{} đã chọn {}!", [self.user_id, target])
        return target_Player

    def chooseEquipment(self, target):

        data = {'options': [card_label(eq.title) for eq in target.equipment]}
        chosen_vi = self.gc.ask_h('select', data, self.user_id)['value']
        equip = VI_TO_CARD.get(chosen_vi, chosen_vi)

        equip_Equipment = [
            eq for eq in target.equipment if eq.title == equip][0]
        return equip_Equipment

    def giveEquipment(self, receiver, eq):

        i = self.equipment.index(eq)
        eq = self.equipment.pop(i)
        receiver.equipment.append(eq)
        eq.holder = receiver

        self.gc.tell_h("{} đã chuyển {} cho {}!", [
                       self.user_id, eq.title, receiver.user_id])
        self.gc.update_h()

    def hasEquipment(self, equipment_name):
        return equipment_name in [eq.title for eq in self.equipment]

    def attack(self, other, amount, dryrun=False):

        is_attack = True
        successful = (amount != 0)
        for eq in self.equipment:
            if eq.use:
                amount = eq.use(is_attack, successful, amount)

        has_spear = self.hasEquipment("Spear of Longinus")
        is_hunter = self.character.alleg == C.Alleg.Hunter
        is_revealed = self.state == C.PlayerState.Revealed
        if successful and is_hunter and is_revealed and has_spear:
            if not dryrun:
                self.gc.tell_h("{} tấn công bằng {}!", [
                               self.user_id, "Spear of Longinus"])
            amount += 2

        dealt = other.defend(self, amount, dryrun)

        if dealt > 0:
            if self.modifiers['damage_dealt_fn']:
                self.modifiers['damage_dealt_fn'](self)

        return dealt

    def defend(self, other, amount, dryrun=False):

        if self.modifiers['guardian_angel']:
            if not dryrun:
                self.gc.tell_h("{} của {} đã che chắn toàn bộ sát thương!", [
                               "Guardian Angel", self.user_id])
            return 0

        is_attack = False
        successful = False
        for eq in self.equipment:
            if eq.use:
                amount = eq.use(is_attack, successful, amount)

        dealt = amount
        if dryrun:
            return dealt

        self.moveDamage(-dealt, attacker=other, from_attack=True)
        self.gc.tell_h("{} đánh trúng {} gây {} sát thương!", [
                       other.user_id, self.user_id, dealt])

        if self.isAlive():
            if self.modifiers['counterattack']:
                self.gc.tell_h(
                    "{} ({}) đang quyết định có phản công không!",
                    [self.user_id, "Werewolf"])
                answer = self.gc.ask_h(
                    'confirm', {'options': ["Phản công", DECLINE]},
                    self.user_id)['value']

                if answer != DECLINE:
                    self.gc.tell_h("{} đang phản công!", [self.user_id])

                    dice_type = self.modifiers['attack_dice_type']
                    if self.hasEquipment("Cursed Sword Masamune"):
                        self.gc.tell_h(
                            "{} đổ xúc xắc 4 mặt vì cầm {}!",
                            [self.user_id, "Cursed Sword Masamune"]
                        )
                        dice_type = {'four': True, 'six': False}
                    roll_result = self.rollDice(**dice_type, binop=sub)
                    self.attack(other, roll_result)
                else:
                    self.gc.tell_h(
                        "{} từ chối phản công.",
                        [self.user_id]
                    )

        return dealt

    def moveDamage(self, damage_change, attacker, from_attack=False):

        if damage_change < 0:
            self.gc.show_h({'type': 'damage', 'player': self.dump()})

        self.damage = min(self.damage - damage_change,
                          self.character.max_damage)
        self.damage = max(0, self.damage)
        self.checkDeath(attacker, from_attack=from_attack)
        return self.damage

    def setDamage(self, damage, attacker, from_attack=False):
        if damage < self.damage:
            self.gc.show_h({'type': 'damage', 'player': self.dump()})
        self.damage = damage
        self.checkDeath(attacker, from_attack=from_attack)

    def checkDeath(self, attacker, from_attack=False):
        if self.damage >= self.character.max_damage:
            self.gc.update_h()
            self.die(attacker, from_attack=from_attack)
        self.gc.update_h()

    def die(self, attacker, from_attack=False):

        R.reveal_lock.acquire()
        self.state = C.PlayerState.Dead
        R.reveal_lock.release()

        display_data = {'type': 'die', 'player': self.dump()}
        self.gc.show_h(display_data)

        if self.equipment and self != attacker:

            has_silver_rosary = ("Silver Rosary" in [
                                 e.title for e in attacker.equipment])
            # Sửa bug Bob 7–8 người: chỉ cướp toàn bộ khi hạ gục bằng đòn tấn công trực tiếp
            has_steal_all_mod = attacker.modifiers['steal_all_on_kill'] and from_attack

            if has_silver_rosary or has_steal_all_mod:

                if has_silver_rosary:
                    self.gc.tell_h(
                        "{} của {} giúp lấy toàn bộ trang bị của {}!",
                        ["Silver Rosary", attacker.user_id, self.user_id]
                    )
                else:
                    msg = "{} ({}) đã lấy toàn bộ trang bị của {} "
                    msg += "nhờ kỹ năng đặc biệt!"
                    self.gc.tell_h(
                        msg,
                        [attacker.user_id, "Bob", self.user_id]
                    )

                attacker.equipment += self.equipment
                for eq in attacker.equipment:
                    eq.holder = attacker
                self.equipment = []
                self.gc.update_h()

            else:

                self.gc.ask_h(
                    'confirm', {
                        'options': [
                            'Lấy trang bị từ {}'.format(self.user_id)
                        ]
                    }, attacker.user_id
                )
                equip_Equipment = attacker.chooseEquipment(self)

                self.giveEquipment(attacker, equip_Equipment)

        while self.equipment:
            eq = self.equipment.pop()
            if eq.color == C.CardType.Black:
                self.gc.black_cards.addToDiscard(eq)
            elif eq.color == C.CardType.White:
                self.gc.white_cards.addToDiscard(eq)

        self.location = None

    def move(self, location):
        self.location = location
        self.gc.update_h()

    def dump(self):
        return {
            'user_id': self.user_id,
            'socket_id': self.socket_id,
            'color': self.color,
            'state': self.state.value,
            'equipment': [eq.dump() for eq in self.equipment],
            'damage': self.damage,
            'character': self.character.dump() if self.character else {},
            'location': self.location.dump() if self.location else {},
            'special_active': self.special_active,
            'ai': self.ai,
            'delexicalizations': self.delexicalizations
        }
