import card
import deck
import character
import area
import single_use
import hermit
import win_conditions
import specials

from constants import Alleg, CardType

# elements.py
# Encodes all characters, win conditions, special abilities,
# game areas, decks, and cards in an element factory. Every
# game context is initialized with its own element factory.


class ElementFactory:
    """Make all elements needed for the game."""

    def __init__(self):

        # Bộ bài Trắng
        white_cards = [
            card.Card(
                title="Mystic Compass",
                desc=("Khi di chuyển, bạn được đổ xúc xắc 2 lần "
                      "và chọn kết quả muốn dùng."),
                color=CardType.White,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Talisman",
                desc=("Bạn không nhận sát thương từ các lá bài Đen: "
                      "'Nhện Khát Máu', 'Dơi Hút Máu' hoặc 'Thuốc Nổ'."),
                color=CardType.White,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Fortune Brooch",
                desc=("Bạn không nhận sát thương từ khu vực "
                      "'Rừng Kỳ Bí'. Bạn vẫn có thể được hồi máu tại đó."),
                color=CardType.White,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Silver Rosary",
                desc=("Nếu bạn hạ gục nhân vật khác, "
                      "bạn lấy toàn bộ trang bị của họ."),
                color=CardType.White,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Spear of Longinus",
                desc=("Nếu bạn là Thợ Săn đã lộ diện và "
                      "đòn tấn công trúng, bạn gây thêm 2 sát thương."),
                color=CardType.White,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Advent",
                desc=("Nếu bạn là Thợ Săn, bạn có thể lộ diện "
                      "(hoặc nếu đã lộ diện) để hồi đầy máu."),
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.advent
            ),
            card.Card(
                title="Disenchant Mirror",
                desc=("Nếu bạn thuộc phe Bóng Tối (trừ Unknown), "
                      "bạn bắt buộc phải lộ diện danh tính."),
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.disenchant_mirror
            ),
            card.Card(
                title="Blessing",
                desc=("Chọn một người khác và đổ xúc xắc 6 mặt. "
                      "Người đó hồi số sát thương bằng kết quả xúc xắc."),
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.blessing
            ),
            card.Card(
                title="Chocolate",
                desc=("Nếu bạn là Allie, Ellen hoặc Ultra Soul "
                      "(Agnes, Emi, Unknown chưa có trong bản này), "
                      "bạn có thể lộ diện để hồi đầy máu."),
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.chocolate
            ),
            card.Card(
                title="Concealed Knowledge",
                desc="Khi lượt này kết thúc, bạn được đi thêm một lượt nữa.",
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.concealed_knowledge
            ),
            card.Card(
                title="Guardian Angel",
                desc=("Bạn không nhận sát thương từ đòn tấn công trực tiếp "
                      "của người khác cho đến đầu lượt tiếp theo."),
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.guardian_angel
            ),
            card.Card(
                title="Holy Robe",
                desc=("Đòn tấn công của bạn giảm 1 sát thương và "
                      "sát thương bạn nhận từ đòn tấn công cũng giảm 1."),
                color=CardType.White,
                holder=None,
                is_equip=True,
                use=lambda is_attack, successful, amt: max(
                    0, amt - 1)  # áp dụng cho cả tấn công và phòng thủ
            ),
            card.Card(
                title="Flare of Judgement",
                desc="Tất cả nhân vật khác (trừ bạn) nhận 2 sát thương.",
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.judgement
            ),
            card.Card(
                title="First Aid",
                desc=("Đặt sát thương của một nhân vật bất kỳ về 7 "
                      "(có thể chọn bản thân)."),
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.first_aid
            ),
            card.Card(
                title="Holy Water of Healing",
                desc="Hồi 2 sát thương cho bản thân.",
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.holy_water
            ),
            card.Card(
                title="Holy Water of Healing",
                desc="Hồi 2 sát thương cho bản thân.",
                color=CardType.White,
                holder=None,
                is_equip=False,
                use=single_use.holy_water
            )
        ]

        # Bộ bài Đen
        black_cards = [
            card.Card(
                title="Cursed Sword Masamune",
                desc=("Bạn bắt buộc phải tấn công trong lượt của mình. "
                      "Đòn đánh này chỉ đổ xúc xắc 4 mặt."),
                color=CardType.Black,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Machine Gun",
                desc=("Đòn tấn công của bạn trúng tất cả người trong tầm đánh "
                      "(chỉ đổ xúc xắc một lần)."),
                color=CardType.Black,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Handgun",
                desc="Tất cả các vùng khác (ngoài vùng bạn đứng) trở thành tầm đánh của bạn.",
                color=CardType.Black,
                holder=None,
                is_equip=True,
                use=None
            ),
            card.Card(
                title="Butcher Knife",
                desc="Nếu đòn tấn công trúng, bạn gây thêm 1 sát thương.",
                color=CardType.Black,
                holder=None,
                is_equip=True,
                use=lambda is_attack, successful, amt: amt +
                1 if (is_attack and successful) else amt
            ),
            card.Card(
                title="Chainsaw",
                desc="Nếu đòn tấn công trúng, bạn gây thêm 1 sát thương.",
                color=CardType.Black,
                holder=None,
                is_equip=True,
                use=lambda is_attack, successful, amt: amt +
                1 if (is_attack and successful) else amt
            ),
            card.Card(
                title="Rusted Broad Axe",
                desc="Nếu đòn tấn công trúng, bạn gây thêm 1 sát thương.",
                color=CardType.Black,
                holder=None,
                is_equip=True,
                use=lambda is_attack, successful, amt: amt +
                1 if (is_attack and successful) else amt
            ),
            card.Card(
                title="Moody Goblin",
                desc="Bạn cướp một lá trang bị từ nhân vật bất kỳ.",
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.moody_goblin
            ),
            card.Card(
                title="Moody Goblin",
                desc="Bạn cướp một lá trang bị từ nhân vật bất kỳ.",
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.moody_goblin
            ),
            card.Card(
                title="Bloodthirsty Spider",
                desc=("Gây 2 sát thương cho một nhân vật bất kỳ "
                      "và bản thân bạn cũng nhận 2 sát thương."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.bloodthirsty_spider
            ),
            card.Card(
                title="Vampire Bat",
                desc=("Gây 2 sát thương cho một nhân vật bất kỳ "
                      "và hồi 1 sát thương cho bản thân."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.vampire_bat
            ),
            card.Card(
                title="Vampire Bat",
                desc=("Gây 2 sát thương cho một nhân vật bất kỳ "
                      "và hồi 1 sát thương cho bản thân."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.vampire_bat
            ),
            card.Card(
                title="Vampire Bat",
                desc=("Gây 2 sát thương cho một nhân vật bất kỳ "
                      "và hồi 1 sát thương cho bản thân."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.vampire_bat
            ),
            card.Card(
                title="Diabolic Ritual",
                desc=("Nếu bạn thuộc phe Bóng Tối, bạn có thể lộ diện "
                      "(hoặc nếu đã lộ diện) để hồi đầy máu."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.diabolic_ritual
            ),
            card.Card(
                title="Banana Peel",
                desc=("Đưa một lá trang bị của bạn cho người khác. "
                      "Nếu không có trang bị, bạn nhận 1 sát thương."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.banana_peel
            ),
            card.Card(
                title="Dynamite",
                desc=("Đổ 2 xúc xắc và gây 3 sát thương cho tất cả nhân vật "
                      "ở khu vực tương ứng tổng điểm (ra 7 không có gì xảy ra)."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.dynamite
            ),
            card.Card(
                title="Spiritual Doll",
                desc=("Chọn một nhân vật và đổ xúc xắc 6 mặt. "
                      "Nếu ra 1–4, họ nhận 3 sát thương. "
                      "Nếu ra 5–6, bạn nhận 3 sát thương."),
                color=CardType.Black,
                holder=None,
                is_equip=False,
                use=single_use.spiritual_doll
            )
        ]

        # Bộ bài Ẩn Sĩ
        hermit_cards = [
            card.Card(
                title="Hermit\'s Blackmail",
                desc=("Ta đoán ngươi là Trung Lập hoặc Thợ Săn. "
                      "Nếu đúng, hãy đưa 1 trang bị cho người rút "
                      "hoặc nhận 1 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.blackmail
            ),
            card.Card(
                title="Hermit\'s Blackmail",
                desc=("Ta đoán ngươi là Trung Lập hoặc Thợ Săn. "
                      "Nếu đúng, hãy đưa 1 trang bị cho người rút "
                      "hoặc nhận 1 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.blackmail
            ),
            card.Card(
                title="Hermit\'s Greed",
                desc=("Ta đoán ngươi là Trung Lập hoặc Bóng Tối. "
                      "Nếu đúng, hãy đưa 1 trang bị cho người rút "
                      "hoặc nhận 1 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.greed
            ),
            card.Card(
                title="Hermit\'s Greed",
                desc=("Ta đoán ngươi là Trung Lập hoặc Bóng Tối. "
                      "Nếu đúng, hãy đưa 1 trang bị cho người rút "
                      "hoặc nhận 1 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.greed
            ),
            card.Card(
                title="Hermit\'s Anger",
                desc=("Ta đoán ngươi là Thợ Săn hoặc Bóng Tối. "
                      "Nếu đúng, hãy đưa 1 trang bị cho người rút "
                      "hoặc nhận 1 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.anger
            ),
            card.Card(
                title="Hermit\'s Anger",
                desc=("Ta đoán ngươi là Thợ Săn hoặc Bóng Tối. "
                      "Nếu đúng, hãy đưa 1 trang bị cho người rút "
                      "hoặc nhận 1 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.anger
            ),
            card.Card(
                title="Hermit\'s Slap",
                desc="Ta đoán ngươi là Thợ Săn. Nếu đúng, nhận 1 sát thương!",
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.slap
            ),
            card.Card(
                title="Hermit\'s Slap",
                desc="Ta đoán ngươi là Thợ Săn. Nếu đúng, nhận 1 sát thương!",
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.slap
            ),
            card.Card(
                title="Hermit\'s Spell",
                desc="Ta đoán ngươi là Bóng Tối. Nếu đúng, nhận 1 sát thương!",
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.spell
            ),
            card.Card(
                title="Hermit\'s Exorcism",
                desc="Ta đoán ngươi là Bóng Tối. Nếu đúng, nhận 2 sát thương!",
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.exorcism
            ),
            card.Card(
                title="Hermit\'s Nurturance",
                desc=("Ta đoán ngươi là Trung Lập. Nếu đúng, hồi 1 sát thương! "
                      "(Nếu đang 0 sát thương thì nhận 1 sát thương!)"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.nurturance
            ),
            card.Card(
                title="Hermit\'s Aid",
                desc=("Ta đoán ngươi là Thợ Săn. Nếu đúng, hồi 1 sát thương! "
                      "(Nếu đang 0 sát thương thì nhận 1 sát thương!)"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.aid
            ),
            card.Card(
                title="Hermit\'s Huddle",
                desc=("Ta đoán ngươi là Bóng Tối. Nếu đúng, hồi 1 sát thương! "
                      "(Nếu đang 0 sát thương thì nhận 1 sát thương!)"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.huddle
            ),
            card.Card(
                title="Hermit\'s Lesson",
                desc=("Ta đoán máu tối đa của ngươi từ 12 trở lên. "
                      "Nếu đúng, nhận 2 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.lesson
            ),
            card.Card(
                title="Hermit\'s Bully",
                desc=("Ta đoán máu tối đa của ngươi từ 11 trở xuống. "
                      "Nếu đúng, nhận 1 sát thương!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.bully
            ),
            card.Card(
                title="Hermit\'s Prediction",
                desc=("Ngươi phải tiết lộ bí mật thông tin nhân vật "
                      "của mình cho người rút bài!"),
                color=CardType.Hermit,
                holder=None,
                is_equip=False,
                use=hermit.prediction
            )
        ]

        # Khởi tạo các bộ bài
        self.WHITE_DECK = deck.Deck(cards=white_cards)
        self.BLACK_DECK = deck.Deck(cards=black_cards)
        self.HERMIT_DECK = deck.Deck(cards=hermit_cards)

        # Khởi tạo nhân vật

        self.CHARACTERS = [
            character.Character(
                name="Valkyrie",
                alleg=Alleg.Shadow,
                max_damage=13,
                win_cond=win_conditions.shadow,
                win_cond_desc="Tất cả Thợ Săn (hoặc 3 Trung Lập) bị tiêu diệt.",
                special=specials.valkyrie,
                special_desc=("Khi tấn công, chỉ đổ xúc xắc 4 mặt "
                              "và gây sát thương bằng đúng số điểm đó."),
                resource_id="valkyrie"
            ),
            character.Character(
                name="Vampire",
                alleg=Alleg.Shadow,
                max_damage=13,
                win_cond=win_conditions.shadow,
                win_cond_desc="Tất cả Thợ Săn (hoặc 3 Trung Lập) bị tiêu diệt.",
                special=specials.vampire,
                special_desc=("Nếu tấn công trúng và gây sát thương, "
                              "bạn hồi 2 sát thương cho bản thân."),
                resource_id="vampire"
            ),
            character.Character(
                name="Werewolf",
                alleg=Alleg.Shadow,
                max_damage=14,
                win_cond=win_conditions.shadow,
                win_cond_desc="Tất cả Thợ Săn (hoặc 3 Trung Lập) bị tiêu diệt.",
                special=specials.werewolf,
                special_desc=("Ngay sau khi bị tấn công, "
                              "bạn có thể phản công lại kẻ đánh."),
                resource_id="werewolf"
            ),
            character.Character(
                name="Ultra Soul",
                alleg=Alleg.Shadow,
                max_damage=11,
                win_cond=win_conditions.shadow,
                win_cond_desc="Tất cả Thợ Săn (hoặc 3 Trung Lập) bị tiêu diệt.",
                special=specials.ultra_soul,
                special_desc=("Đầu lượt của bạn, có thể gây 3 sát thương "
                              "cho 1 người đang đứng ở Cổng Âm Phủ."),
                resource_id="ultra-soul"
            ),
            character.Character(
                name="Allie",
                alleg=Alleg.Neutral,
                max_damage=8,
                win_cond=win_conditions.allie,
                win_cond_desc="Bạn còn sống khi trò chơi kết thúc.",
                special=specials.allie,
                special_desc="Một lần mỗi ván, bạn được hồi đầy máu.",
                resource_id="allie"
            ),
            character.Character(
                name="Bob",
                alleg=Alleg.Neutral,
                max_damage=10,
                win_cond=win_conditions.bob,
                win_cond_desc="Bạn sở hữu từ 5 lá trang bị trở lên.",
                special=specials.bob,
                special_desc=("Nếu đòn đánh của bạn gây từ 2 sát thương trở lên, "
                              "bạn có thể cướp 1 trang bị thay vì gây sát thương."),
                resource_id="bob1",
                modifiers={'min_players': 4, 'max_players': 6}
            ),
            character.Character(
                name="Bob",
                alleg=Alleg.Neutral,
                max_damage=10,
                win_cond=win_conditions.bob,
                win_cond_desc="Bạn sở hữu từ 5 lá trang bị trở lên.",
                special=specials.bob,
                special_desc=("Nếu đòn tấn công của bạn hạ gục người chơi khác, "
                              "bạn lấy toàn bộ trang bị của họ."),
                resource_id="bob2",
                modifiers={'min_players': 7, 'max_players': 8}
            ),
            character.Character(
                name="Catherine",
                alleg=Alleg.Neutral,
                max_damage=11,
                win_cond=win_conditions.catherine,
                win_cond_desc=("Bạn chết đầu tiên hoặc là một trong "
                               "2 người sống sót cuối cùng."),
                special=specials.catherine,
                special_desc="Đầu mỗi lượt, bạn tự động hồi 1 sát thương.",
                resource_id="catherine"
            ),
            character.Character(
                name="George",
                alleg=Alleg.Hunter,
                max_damage=14,
                win_cond=win_conditions.hunter,
                win_cond_desc="Tất cả phe Bóng Tối bị tiêu diệt.",
                special=specials.george,
                special_desc=("Một lần mỗi ván vào đầu lượt, chọn 1 người "
                              "và gây sát thương bằng kết quả xúc xắc 4 mặt."),
                resource_id="george"
            ),
            character.Character(
                name="Fu-ka",
                alleg=Alleg.Hunter,
                max_damage=12,
                win_cond=win_conditions.hunter,
                win_cond_desc="Tất cả phe Bóng Tối bị tiêu diệt.",
                special=specials.fuka,
                special_desc=("Một lần mỗi ván vào đầu lượt, "
                              "đặt sát thương của một người bất kỳ thành 7."),
                resource_id="fu-ka"
            ),
            character.Character(
                name="Franklin",
                alleg=Alleg.Hunter,
                max_damage=12,
                win_cond=win_conditions.hunter,
                win_cond_desc="Tất cả phe Bóng Tối bị tiêu diệt.",
                special=specials.franklin,
                special_desc=("Một lần mỗi ván vào đầu lượt, chọn 1 người "
                              "và gây sát thương bằng kết quả xúc xắc 6 mặt."),
                resource_id="franklin"
            ),
            character.Character(
                name="Ellen",
                alleg=Alleg.Hunter,
                max_damage=10,
                win_cond=win_conditions.hunter,
                win_cond_desc="Tất cả phe Bóng Tối bị tiêu diệt.",
                special=specials.ellen,
                special_desc=("Một lần mỗi ván vào đầu lượt, chọn 1 người "
                              "và vô hiệu hóa vĩnh viễn kỹ năng đặc biệt của họ."),
                resource_id="ellen"
            )
        ]

        # Khởi tạo 6 khu vực
        self.AREAS = [
            area.Area(
                name="Hermit's Cabin",
                desc="Rút 1 lá Bài Ẩn Sĩ và đưa cho người khác.",
                domain=[2, 3],
                action=lambda gc, player: player.drawCard(gc.hermit_cards),
                resource_id="hermits-cabin"
            ),
            area.Area(
                name="Underworld Gate",
                desc="Rút 1 lá từ bộ bài bạn chọn (Trắng, Đen hoặc Ẩn Sĩ).",
                domain=[4, 5],
                action=area.underworld_gate_action,
                resource_id="underworld-gate"
            ),
            area.Area(
                name="Church",
                desc="Rút 1 lá Bài Trắng.",
                domain=[6],
                action=lambda gc, player: player.drawCard(gc.white_cards),
                resource_id="church"
            ),
            area.Area(
                name="Cemetery",
                desc="Rút 1 lá Bài Đen.",
                domain=[8],
                action=lambda gc, player: player.drawCard(gc.black_cards),
                resource_id="cemetery"
            ),
            area.Area(
                name="Weird Woods",
                desc="Hồi 1 sát thương hoặc gây 2 sát thương cho người bất kỳ.",
                domain=[9],
                action=area.weird_woods_action,
                resource_id="weird-woods"
            ),
            area.Area(
                name="Erstwhile Altar",
                desc="Cướp 1 lá trang bị từ người chơi bất kỳ.",
                domain=[10],
                action=area.erstwhile_altar_action,
                resource_id="erstwhile-altar"
            )
        ]
