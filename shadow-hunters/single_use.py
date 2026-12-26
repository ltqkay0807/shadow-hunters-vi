import constants as C

# single_use.py
# Triển khai hiệu ứng các lá bài dùng một lần.

# Bài Trắng dùng một lần


def first_aid(args):
    """Chọn một người chơi để đặt sát thương về 7 (có thể chọn bản thân)"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Dùng Sơ Cứu"]}, args['self'].user_id)
    target_Player = args['self'].choosePlayer(include_self=True)
    target_Player.setDamage(7, args['self'])
    args['self'].gc.tell_h("{} đã dùng {} lên {}!", [
                           args['self'].user_id, args['card'].title,
                           target_Player.user_id])


def judgement(args):
    """Gây 2 sát thương cho tất cả người chơi khác"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Phát động Phán Xét"]}, args['self'].user_id)
    for p in args['self'].gc.getLivePlayers(lambda x: (x != args['self'])):
        p.moveDamage(-2, args['self'])


def holy_water(args):
    """Hồi 2 sát thương cho bản thân"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Tự hồi máu"]}, args['self'].user_id)
    args['self'].moveDamage(2, args['self'])


def advent(args):
    """Nếu là Thợ Săn, có thể lộ diện (hoặc nếu đã lộ) để hồi đầy máu"""

    data = {'options': ["Không làm gì"]}
    if args['self'].character.alleg == C.Alleg.Hunter:
        if args['self'].state == C.PlayerState.Hidden:
            data['options'].append("Lộ diện và hồi đầy máu")
        else:
            data['options'].append("Hồi đầy máu")

    decision = args['self'].gc.ask_h(
        'yesno', data, args['self'].user_id)['value']
    if decision == "Không làm gì":
        args['self'].gc.tell_h("{} không làm gì.", [args['self'].user_id])
    elif decision == "Lộ diện và hồi đầy máu":
        args['self'].reveal()
        args['self'].setDamage(0, args['self'])
    else:
        args['self'].setDamage(0, args['self'])


def disenchant_mirror(args):
    """Nếu là Bóng Tối (trừ Unknown), bắt buộc lộ diện"""

    data = {'options': ["Không làm gì"]}
    is_shadow = args['self'].character.alleg == C.Alleg.Shadow
    if is_shadow and args['self'].character.name != "Unknown":
        data = {'options': ["Lộ diện"]}

    decision = args['self'].gc.ask_h(
        'yesno', data, args['self'].user_id)['value']
    if decision == "Không làm gì":
        args['self'].gc.tell_h("{} không làm gì.", [args['self'].user_id])
    else:
        args['self'].reveal()


def blessing(args):
    """Chọn người khác và đổ xúc xắc 6 mặt để hồi máu"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Ban phước cho ai đó"]}, args['self'].user_id)
    target = args['self'].choosePlayer()

    roll_result = args['self'].rollDice(four=False, six=True)

    target.moveDamage(roll_result, args['self'])
    args['self'].gc.tell_h("Phước lành đã hồi {} sát thương cho {}!", [
                           roll_result, target.user_id])


def chocolate(args):
    """Nếu là Allie, Ellen hoặc Ultra Soul (hoặc Agnes, Emi, Unknown), có thể lộ diện để hồi đầy máu"""

    data = {'options': ["Không làm gì"]}
    low_hp = ["Allie", "Agnes", "Emi", "Ellen", "Ultra Soul", "Unknown"]
    if args['self'].character.name in low_hp:
        if args['self'].state == C.PlayerState.Hidden:
            data['options'].append("Lộ diện và hồi đầy máu")
        else:
            data['options'].append("Hồi đầy máu")

    decision = args['self'].gc.ask_h(
        'yesno', data, args['self'].user_id)['value']
    if decision == "Không làm gì":
        args['self'].gc.tell_h("{} không làm gì.", [args['self'].user_id])
    elif decision == "Lộ diện và hồi đầy máu":
        args['self'].reveal()
        args['self'].setDamage(0, args['self'])
    else:
        args['self'].setDamage(0, args['self'])


def concealed_knowledge(args):
    """Người chơi hiện tại được thêm một lượt nữa ngay sau lượt này"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Dùng Tri Thức Ẩn Giấu"]},
        args['self'].user_id)
    args['self'].gc.turn_order.insert(
        args['self'].gc.turn_order.index(args['self']), args['self'])


def guardian_angel(args):
    """Miễn sát thương tấn công trực tiếp cho tới đầu lượt sau"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Triệu hồi Thiên Thần Hộ Mệnh"]},
        args['self'].user_id)
    args['self'].modifiers['guardian_angel'] = True

# Bài Đen dùng một lần


def bloodthirsty_spider(args):
    """Gây 2 sát thương cho mục tiêu và bản thân nhận 2 sát thương"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Triệu hồi Nhện Khát Máu"]},
        args['self'].user_id)
    target = args['self'].choosePlayer()

    if target.hasEquipment("Talisman"):
        args['self'].gc.tell_h("{} của {} đã bảo vệ họ khỏi sát thương!", [
                               "Talisman", target.user_id])
    else:
        target.moveDamage(-2, args['self'])

    # Sửa bug: Bùa Hộ Mệnh (Talisman) cũng bảo vệ chính người rút lá Nhện Khát Máu
    if args['self'].hasEquipment("Talisman"):
        args['self'].gc.tell_h("{} của {} đã bảo vệ họ khỏi sát thương!", [
                               "Talisman", args['self'].user_id])
    else:
        args['self'].moveDamage(-2, args['self'])


def vampire_bat(args):
    """Gây 2 sát thương cho mục tiêu và hồi 1 sát thương cho bản thân"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Triệu hồi Dơi Hút Máu"]}, args['self'].user_id)
    target = args['self'].choosePlayer()

    if target.hasEquipment("Talisman"):
        args['self'].gc.tell_h("{} của {} đã bảo vệ họ khỏi sát thương!", [
                               "Talisman", target.user_id])
    else:
        target.moveDamage(-2, args['self'])
        args['self'].moveDamage(1, args['self'])


def moody_goblin(args):
    """Cướp một trang bị từ người chơi khác"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Cướp một trang bị"]},
        args['self'].user_id)
    target_Player = args['self'].choosePlayer(
        filter_fn=lambda x: len(x.equipment))
    if target_Player:
        equip_Equipment = args['self'].chooseEquipment(target_Player)
        target_Player.giveEquipment(args['self'], equip_Equipment)
    else:
        args['self'].gc.tell_h("Không ai có trang bị để {} cướp.", [
                               args['self'].user_id])


def diabolic_ritual(args):
    """Nếu là Bóng Tối, có thể lộ diện (hoặc nếu đã lộ) để hồi đầy máu"""

    # Sửa bug: cho phép Bóng Tối đã lộ diện vẫn được hồi đầy máu giống Advent/Chocolate
    data = {'options': ["Không làm gì"]}
    is_shadow = args['self'].character.alleg == C.Alleg.Shadow
    if is_shadow:
        if args['self'].state == C.PlayerState.Hidden:
            data['options'].append("Lộ diện và hồi đầy máu")
        else:
            data['options'].append("Hồi đầy máu")

    decision = args['self'].gc.ask_h(
        'yesno', data, args['self'].user_id)['value']
    if decision == "Không làm gì":
        args['self'].gc.tell_h("{} không làm gì.", [args['self'].user_id])
    elif decision == "Lộ diện và hồi đầy máu":
        args['self'].reveal()
        args['self'].setDamage(0, args['self'])
    else:
        args['self'].setDamage(0, args['self'])


def banana_peel(args):
    """Đưa 1 trang bị cho người khác, nếu không có thì nhận 1 sát thương"""

    if len(args['self'].equipment):
        data = {'options': ["Đưa một trang bị", "Nhận 1 sát thương"]}
    else:
        data = {'options': ["Nhận 1 sát thương"]}

    decision = args['self'].gc.ask_h(
        'yesno', data, args['self'].user_id)['value']
    if decision == "Đưa một trang bị":
        args['self'].gc.tell_h(
            "{} đang chọn một trang bị để đưa đi...",
            [args['self'].user_id]
        )
        eq = args['self'].chooseEquipment(args['self'])

        receiver = args['self'].choosePlayer()
        args['self'].giveEquipment(receiver, eq)

    else:
        args['self'].moveDamage(-1, args['self'])
        args['self'].gc.tell_h("{} nhận {} sát thương.", [
                               args['self'].user_id, 1])


def dynamite(args):
    """Đổ 2 xúc xắc và gây 3 sát thương cho tất cả người ở khu vực tương ứng"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Châm ngòi thuốc nổ"]}, args['self'].user_id)
    args['self'].gc.tell_h("{} đang đổ xúc xắc xem thuốc nổ rơi vào đâu...", [
                           args['self'].user_id])
    roll_result = args['self'].rollDice()

    if roll_result == 7:
        args['self'].gc.tell_h("Không có chuyện gì xảy ra.", [])

    else:
        destination_Area = args['self'].gc.getAreaFromRoll(roll_result)
        destination = destination_Area.name

        args['self'].gc.tell_h("{} đã làm nổ tung {}!", ["Dynamite", destination])
        affected_players = args['self'].gc.getPlayersAt(destination)
        for p in affected_players:
            if p.hasEquipment("Talisman"):
                args['self'].gc.tell_h("{} của {} đã bảo vệ họ khỏi sát thương!", [
                                       "Talisman", p.user_id])
            else:
                p.moveDamage(-3, args['self'])


def spiritual_doll(args):
    """Chọn mục tiêu và đổ d6: 1–4 mục tiêu mất 3 máu, 5–6 bản thân mất 3 máu"""

    args['self'].gc.ask_h(
        'confirm', {'options': ["Dùng Búp Bê Tâm Linh"]}, args['self'].user_id)
    target = args['self'].choosePlayer()

    roll_result = args['self'].rollDice(four=False, six=True)

    if roll_result >= 5:
        args['self'].moveDamage(-3, args['self'])
        args['self'].gc.tell_h('{} phản tác dụng lên {}!', [
                               args['card'].title, args['self'].user_id])
    else:
        target.moveDamage(-3, args['self'])
        args['self'].gc.tell_h('{} đã nguyền rủa {}!', [
                               args['card'].title, target.user_id])
