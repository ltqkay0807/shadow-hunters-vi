# specials.py
from vi import DECLINE

# Trung Lập


def allie(gc, player, turn_pos):
    # BẤT KỲ LÚC NÀO
    if turn_pos == 'now':
        if not player.modifiers['special_used']:

            # Thông báo
            gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                      player.user_id, player.character.name,
                      player.character.special_desc])

            # Hồi đầy máu
            player.setDamage(0, player)

            # Đánh dấu đã dùng
            player.modifiers['special_used'] = True


def bob(gc, player, turn_pos):
    if not player.modifiers['special_used']:
        if 4 <= len(gc.players) <= 6:
            player.modifiers['steal_for_damage'] = True
        else:
            player.modifiers['steal_all_on_kill'] = True


def catherine(gc, player, turn_pos):
    # ĐẦU LƯỢT
    if turn_pos == 'start' and (not player.modifiers['special_used']):

        # Thông báo
        gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                  player.user_id, player.character.name,
                  player.character.special_desc])

        # Catherine bắt buộc hồi 1 sát thương đầu lượt
        player.moveDamage(1, player)

# Thợ Săn


def george(gc, player, turn_pos):
    # ĐẦU LƯỢT
    if turn_pos == 'start':
        if not player.modifiers['special_used']:
            player.modifiers['special_used'] = True

            # Thông báo
            gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                      player.user_id, player.character.name,
                      player.character.special_desc])

            # Chọn mục tiêu
            target_Player = player.choosePlayer()

            # Đổ xúc xắc 4 mặt và gây sát thương
            roll_result = player.rollDice(four=True, six=False)
            target_Player.moveDamage(-1 * roll_result, player)
            gc.tell_h("Chiếc búa của {} đã gây {} sát thương cho {}!", [
                      player.user_id, roll_result, target_Player.user_id])


def fuka(gc, player, turn_pos):
    # ĐẦU LƯỢT
    if turn_pos == 'start':
        if not player.modifiers['special_used']:
            player.modifiers['special_used'] = True

            # Thông báo
            gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                      player.user_id, player.character.name,
                      player.character.special_desc])

            # Xác nhận dùng kỹ năng
            player.gc.ask_h(
                'confirm', {'options': ["Dùng kỹ năng đặc biệt"]},
                player.user_id)

            # Đặt sát thương người chơi được chọn thành 7
            target_Player = player.choosePlayer(include_self=True)
            target_Player.setDamage(7, player)
            gc.tell_h("{} đã đặt sát thương của {} thành 7!", [
                      player.user_id, target_Player.user_id])


def franklin(gc, player, turn_pos):

    if turn_pos == 'start':
        if not player.modifiers['special_used']:
            player.modifiers['special_used'] = True

            # Thông báo
            gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                      player.user_id, player.character.name,
                      player.character.special_desc])

            # Chọn mục tiêu
            target_Player = player.choosePlayer()

            # Đổ xúc xắc 6 mặt và gây sát thương
            roll_result = player.rollDice(four=False, six=True)
            target_Player.moveDamage(-1 * roll_result, player)
            gc.tell_h("Tia sét của {} đã gây {} sát thương cho {}!", [
                      player.user_id, roll_result, target_Player.user_id])


def ellen(gc, player, turn_pos):
    # ĐẦU LƯỢT
    if turn_pos == 'start':
        if not player.modifiers['special_used']:
            player.modifiers['special_used'] = True

            # Thông báo
            gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                      player.user_id, player.character.name,
                      player.character.special_desc])

            # Chọn người chơi để vô hiệu hóa kỹ năng đặc biệt
            target_Player = player.choosePlayer()

            # Sửa bug: gán vào target_Player.character.special (và giữ đúng tên người khóa)
            caster_name = player.user_id
            target_Player.resetModifiers()
            target_Player.modifiers['special_used'] = True

            def voided_special(g, target, turn_pos):
                if turn_pos == 'now':
                    g.tell_h(
                        "Kỹ năng đặc biệt của bạn đã bị {} vô hiệu hóa.",
                        [caster_name], target.socket_id
                    )

            target_Player.character.special = voided_special
            msg = "{} đã vô hiệu hóa kỹ năng đặc biệt của {} trong suốt phần còn lại của ván!"
            gc.tell_h(msg, [caster_name, target_Player.user_id])

# Bóng Tối


def valkyrie(gc, player, turn_pos):
    if (not player.modifiers['special_active']) and (
            not player.modifiers['special_used']):
        # Thông báo
        gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                  player.user_id, player.character.name,
                  player.character.special_desc])
        player.modifiers['attack_dice_type'] = {'four': True, 'six': False}
        player.modifiers['special_active'] = True


def vampire(gc, player, turn_pos):
    if (not player.modifiers['special_active']) and (
            not player.modifiers['special_used']):
        # Thông báo
        gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                  player.user_id, player.character.name,
                  player.character.special_desc])
        player.modifiers['damage_dealt_fn'] = lambda player: player.moveDamage(
            2, player)
        player.modifiers['special_active'] = True


def werewolf(gc, player, turn_pos):
    if not player.modifiers['special_used']:
        gc.tell_h("{} ({}) đã kích hoạt kỹ năng đặc biệt: {}", [
                  player.user_id, player.character.name,
                  player.character.special_desc])
        player.modifiers['counterattack'] = True
        player.modifiers['special_active'] = True


def ultra_soul(gc, player, turn_pos):
    # ĐẦU LƯỢT
    if turn_pos == 'start' and (not player.modifiers['special_used']):
        # Chỉ hỏi khi có người khác đang ở Cổng Âm Phủ
        targets = gc.getPlayersAt("Underworld Gate")
        targets = [t for t in targets if t != player]
        if len(targets) > 0:
            gc.tell_h("{} ({}) đã dùng kỹ năng đặc biệt: {}", [
                      player.user_id, player.character.name,
                      player.character.special_desc])
            gc.tell_h("{} đang chọn mục tiêu...", [player.user_id])
            opts = [p.user_id for p in targets]
            opts.append(DECLINE)
            data = {'options': opts}
            target = player.gc.ask_h(
                'select', data, player.user_id)['value']
            if target != DECLINE:
                target_Player = [
                    p for p in gc.getLivePlayers() if p.user_id == target][0]
                target_Player.moveDamage(-3, player)
                gc.tell_h("Tia Sát Hại của {} đã gây {} sát thương cho {}!",
                          [player.user_id, 3, target])
            else:
                gc.tell_h(
                    "{} từ chối dùng Tia Sát Hại.", [player.user_id])
