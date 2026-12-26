import random
from vi import DECLINE


class AgentInterface():
    """Giao diện cho bot tương tác với trò chơi"""

    def __init__(self):
        pass

    def choose_action(self, options, player, gc):
        """Chọn một hành động từ danh sách tùy chọn"""

        raise NotImplementedError

    def choose_reveal(self, player, gc):
        """Trả về True nếu bot chọn lộ diện"""

        raise NotImplementedError


class RandomAgent(AgentInterface):
    """Bot chọn hành động ngẫu nhiên"""

    def choose_action(self, options, player, gc):
        """Chọn ngẫu nhiên một hành động từ danh sách"""

        choices = list(options)
        if DECLINE in choices and len(choices) > 1:
            choices.remove(DECLINE)
        elif 'Decline' in choices and len(choices) > 1:
            choices.remove('Decline')
        return {'value': random.choice(choices)}

    def choose_reveal(self, player, gc):
        """Tăng xác suất lộ diện theo số vòng chơi"""

        reveal_chance = gc.round_count / 20
        return (random.random() <= reveal_chance)


Agent = RandomAgent
