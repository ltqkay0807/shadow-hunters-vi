# vi.py
# Bản đồ tên hiển thị tiếng Việt cho các phần tử giữ khóa tiếng Anh nội bộ.

ALLEG_VI = {
    'Shadow': 'Bóng Tối',
    'Neutral': 'Trung Lập',
    'Hunter': 'Thợ Săn',
}

AREA_VI = {
    "Hermit's Cabin": 'Chòi Ẩn Sĩ',
    'Underworld Gate': 'Cổng Âm Phủ',
    'Church': 'Nhà Thờ',
    'Cemetery': 'Nghĩa Địa',
    'Weird Woods': 'Rừng Kỳ Bí',
    'Erstwhile Altar': 'Bàn Thờ Cổ Xưa',
}

CARD_VI = {
    # White cards
    'Mystic Compass': 'La Bàn Huyền Bí',
    'Talisman': 'Bùa Hộ Mệnh',
    'Fortune Brooch': 'Trâm Cài May Mắn',
    'Silver Rosary': 'Tràng Hạt Bạc',
    'Spear of Longinus': 'Ngọn Giáo Longinus',
    'Advent': 'Giáng Lâm',
    'Disenchant Mirror': 'Gương Giải Ảo',
    'Blessing': 'Phước Lành',
    'Chocolate': 'Sô-cô-la',
    'Concealed Knowledge': 'Tri Thức Ẩn Giấu',
    'Guardian Angel': 'Thiên Thần Hộ Mệnh',
    'Holy Robe': 'Áo Choàng Thánh',
    'Flare of Judgement': 'Ánh Lửa Phán Xét',
    'First Aid': 'Sơ Cứu',
    'Holy Water of Healing': 'Nước Thánh Chữa Lành',
    # Black cards
    'Cursed Sword Masamune': 'Ma Kiếm Masamune',
    'Machine Gun': 'Súng Máy',
    'Handgun': 'Súng Lục',
    'Butcher Knife': 'Dao Phay',
    'Chainsaw': 'Cưa Máy',
    'Rusted Broad Axe': 'Rìu Rỉ Sét',
    'Moody Goblin': 'Yêu Tinh Khó Ở',
    'Bloodthirsty Spider': 'Nhện Khát Máu',
    'Vampire Bat': 'Dơi Hút Máu',
    'Diabolic Ritual': 'Nghi Thức Ác Quỷ',
    'Banana Peel': 'Vỏ Chuối',
    'Dynamite': 'Thuốc Nổ',
    'Spiritual Doll': 'Búp Bê Tâm Linh',
    # Hermit cards
    "Hermit's Blackmail": 'Lời Tống Tiền Của Ẩn Sĩ',
    "Hermit's Greed": 'Lòng Tham Của Ẩn Sĩ',
    "Hermit's Anger": 'Cơn Giận Của Ẩn Sĩ',
    "Hermit's Slap": 'Cái Tát Của Ẩn Sĩ',
    "Hermit's Spell": 'Lời Nguyền Của Ẩn Sĩ',
    "Hermit's Exorcism": 'Lễ Trừ Tà Của Ẩn Sĩ',
    "Hermit's Nurturance": 'Sự Chăm Sóc Của Ẩn Sĩ',
    "Hermit's Aid": 'Sự Trợ Giúp Của Ẩn Sĩ',
    "Hermit's Huddle": 'Hội Ý Của Ẩn Sĩ',
    "Hermit's Lesson": 'Bài Học Của Ẩn Sĩ',
    "Hermit's Bully": 'Sự Bắt Nạt Của Ẩn Sĩ',
    "Hermit's Prediction": 'Lời Tiên Tri Của Ẩn Sĩ',
}

HERMIT_NAME_VI = {
    'Blackmail': 'Lời Tống Tiền',
    'Greed': 'Lòng Tham',
    'Anger': 'Cơn Giận',
    'Slap': 'Cái Tát',
    'Spell': 'Lời Nguyền',
    'Exorcism': 'Lễ Trừ Tà',
    'Nurturance': 'Sự Chăm Sóc',
    'Aid': 'Sự Trợ Giúp',
    'Huddle': 'Hội Ý',
    'Lesson': 'Bài Học',
    'Bully': 'Sự Bắt Nạt',
    'Prediction': 'Lời Tiên Tri',
}

DECLINE = 'Bỏ qua'
HERMIT_CARD_PUBLIC = 'một lá Bài Ẩn Sĩ'

VI_TO_CARD = {v: k for k, v in CARD_VI.items()}
VI_TO_AREA = {v: k for k, v in AREA_VI.items()}
VI_TO_ALLEG = {v: k for k, v in ALLEG_VI.items()}


def card_label(title):
    return CARD_VI.get(title, title)


def area_label(name):
    return AREA_VI.get(name, name)


def alleg_label(name):
    return ALLEG_VI.get(name, name)


def hermit_label(name):
    return HERMIT_NAME_VI.get(name, name)
