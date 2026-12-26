from constants import Alleg
from vi import alleg_label, hermit_label

# hermit.py


class HermitEffect():
    """Mô phỏng hiệu ứng khi rút và sử dụng Bài Ẩn Sĩ"""

    def __init__(self, name, test, dmg, eq_opt=False, hp_test=False):

        self.name = name
        self.test = test
        self.eq_opt = eq_opt
        self.damage_to = lambda t: -1 if dmg > 0 and not t.damage else dmg

        if hp_test:
            self.info = "Máu tối đa của bạn là {}."
            self.info_args = lambda t: [t.character.max_damage]
        else:
            self.info = "Bạn thuộc phe {}."
            self.info_args = lambda t: [alleg_label(t.character.alleg.name)]

    def give_card(self, args):

        args['self'].gc.ask_h(
            'confirm',
            {'options': ["Dùng {}".format(hermit_label(self.name))]},
            args['self'].user_id
        )

        target = args['self'].choosePlayer()

        display_data = args['card'].dump()
        display_data['type'] = 'draw'
        args['self'].gc.show_h(display_data, target.socket_id)
        return target

    def get_options(self, t):

        t.gc.tell_h(self.info, self.info_args(t), t.socket_id)

        d = self.damage_to(t)
        verb = "Hồi" if d > 0 else "Nhận"
        opts = {'options': ["{} {} sát thương".format(verb, str(abs(d)))]}

        if self.eq_opt and len(t.equipment):
            opts['options'].append("Đưa một trang bị")
        return opts

    def apply_decision(self, args, t, decision):

        if decision == "Đưa một trang bị":
            eq = t.chooseEquipment(t)
            t.giveEquipment(args['self'], eq)

        else:
            d = self.damage_to(t)
            verb2 = "đã hồi" if d > 0 else "đã nhận"
            t.moveDamage(d, args['self'])
            t.gc.tell_h("{} {} {} sát thương!", [t.user_id, verb2, abs(d)])

    def no_effect_on(self, t):

        t.gc.tell_h(self.info + " Không làm gì.", self.info_args(t), t.socket_id)
        data = {'options': ['Không làm gì']}
        t.gc.ask_h('confirm', data, t.user_id)

        t.gc.tell_h("{} không làm gì.", [t.user_id])

    def force_reveal(self, args, t):

        t.gc.tell_h("Bạn không còn lựa chọn nào khác. Hãy lộ diện bí mật cho {}.", [
                         args['self'].user_id], t.socket_id)
        t.gc.ask_h('confirm', {'options': ["Lộ diện"]}, t.user_id)

        display_data = {'type': 'reveal', 'player': t.dump()}
        args['self'].gc.show_h(display_data, args['self'].socket_id)
        t.gc.tell_h("{} đã tiết lộ danh tính bí mật cho {}!", [
                         t.user_id, args['self'].user_id])

    def __call__(self, args):

        target = self.give_card(args)

        if self.test(target.character):

            if self.name == "Prediction":
                self.force_reveal(args, target)
                return

            opts = self.get_options(target)

            decision = target.gc.ask_h('yesno', opts, target.user_id)['value']

            self.apply_decision(args, target, decision)

        else:

            self.no_effect_on(target)


# Nếu là Thợ Săn/Trung Lập: nhận 1 sát thương hoặc đưa trang bị
blackmail = HermitEffect(
    "Blackmail",
    lambda c: c.alleg == Alleg.Hunter or c.alleg == Alleg.Neutral,
    -1,
    eq_opt=True
)

# Nếu là Bóng Tối/Trung Lập: nhận 1 sát thương hoặc đưa trang bị
greed = HermitEffect(
    "Greed",
    lambda c: c.alleg == Alleg.Shadow or c.alleg == Alleg.Neutral,
    -1,
    eq_opt=True
)

# Nếu là Thợ Săn/Bóng Tối: nhận 1 sát thương hoặc đưa trang bị
anger = HermitEffect(
    "Anger",
    lambda c: c.alleg == Alleg.Hunter or c.alleg == Alleg.Shadow,
    -1,
    eq_opt=True
)

# Nếu là Thợ Săn: nhận 1 sát thương
slap = HermitEffect("Slap", lambda c: c.alleg == Alleg.Hunter, -1)

# Nếu là Bóng Tối: nhận 1 sát thương
spell = HermitEffect("Spell", lambda c: c.alleg == Alleg.Shadow, -1)

# Nếu là Bóng Tối: nhận 2 sát thương
exorcism = HermitEffect("Exorcism", lambda c: c.alleg == Alleg.Shadow, -2)

# Nếu là Trung Lập: hồi 1 sát thương (hoặc nhận 1 nếu đang 0)
nurturance = HermitEffect("Nurturance", lambda c: c.alleg == Alleg.Neutral, 1)

# Nếu là Thợ Săn: hồi 1 sát thương (hoặc nhận 1 nếu đang 0)
aid = HermitEffect("Aid", lambda c: c.alleg == Alleg.Hunter, 1)

# Nếu là Bóng Tối: hồi 1 sát thương (hoặc nhận 1 nếu đang 0)
huddle = HermitEffect("Huddle", lambda c: c.alleg == Alleg.Shadow, 1)

# Nếu HP tối đa >= 12: nhận 2 sát thương
lesson = HermitEffect("Lesson", lambda c: c.max_damage >= 12, -2, hp_test=True)

# Nếu HP tối đa <= 11: nhận 1 sát thương
bully = HermitEffect("Bully", lambda c: c.max_damage <= 11, -1, hp_test=True)

# Lộ diện bí mật cho người rút
prediction = HermitEffect("Prediction", lambda c: True, 0)
