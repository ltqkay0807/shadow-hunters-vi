# card.py
# Implements the Card object.


from vi import card_label


class Card:
    """
    Lá bài thuộc bất kỳ bộ nào.
    """

    def __init__(self, title, desc, color, holder, is_equip, use):
        self.title = title
        self.desc = desc
        self.color = color
        self.holder = holder
        self.is_equipment = is_equip
        self.use = use

    def dump(self):
        return {
            'title': self.title,
            'display_title': card_label(self.title),
            'desc': self.desc,
            'color': self.color.name,
            'is_equip': self.is_equipment
        }
