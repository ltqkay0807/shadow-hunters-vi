# area.py
# Implements a Area.


from vi import area_label


class Area:
    def __init__(self, name, desc, domain, action, resource_id):
        self.name = name
        self.desc = desc
        self.zone = None
        self.domain = domain
        self.action = action
        self.resource_id = resource_id

    def getAdjacent(self):
        return [a for a in self.zone.areas if a != self][0]

    def dump(self):
        return {
            'name': self.name,
            'display_name': area_label(self.name),
            'desc': self.desc,
            'domain': str(self.domain)
        }

    def __str__(self):
        return str(self.dump())


# Hành động khu vực
def underworld_gate_action(gc, player):

    # Hỏi người chơi muốn rút từ bộ bài nào
    data = {'options': ["Rút bài Trắng",
                        "Rút bài Đen", "Rút bài Ẩn Sĩ"]}
    answer = player.gc.ask_h('select', data, player.user_id)['value']

    # Rút từ bộ bài tương ứng
    if answer == "Rút bài Trắng":
        player.drawCard(gc.white_cards)
    elif answer == "Rút bài Đen":
        player.drawCard(gc.black_cards)
    else:
        player.drawCard(gc.hermit_cards)


def weird_woods_action(gc, player):

    # Chọn người chơi để gây sát thương hoặc hồi máu
    target_Player = player.choosePlayer(include_self=True)

    # Chọn gây sát thương hay hồi máu
    data = {'options': ["Hồi 1 sát thương", "Gây 2 sát thương"]}
    amount = player.gc.ask_h('select', data, player.user_id)['value']
    if amount == "Hồi 1 sát thương":
        gc.tell_h("Sức mạnh của {} đã hồi máu cho {}!", [
                  "Weird Woods", target_Player.user_id])
        target_Player.moveDamage(1, player)
    else:
        if target_Player.hasEquipment("Fortune Brooch"):
            gc.tell_h("{} của {} đã bảo vệ họ khỏi sát thương!", [
                      "Fortune Brooch", target_Player.user_id])
        else:
            gc.tell_h("Sức mạnh của {} đã gây sát thương cho {}!", [
                      "Weird Woods", target_Player.user_id])
            target_Player.moveDamage(-2, player)


def erstwhile_altar_action(gc, player):

    # Chọn người chơi có trang bị để cướp
    target_Player = player.choosePlayer(filter_fn=lambda x: len(x.equipment))
    if target_Player:
        equip_Equipment = player.chooseEquipment(target_Player)
        target_Player.giveEquipment(player, equip_Equipment)
    else:
        gc.tell_h("Không ai có trang bị để {} cướp.", [player.user_id])
