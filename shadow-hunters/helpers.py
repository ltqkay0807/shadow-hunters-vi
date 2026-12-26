from game_context import GameContext
from elements import ElementFactory
from player import Player
from vi import (
    alleg_label, area_label, card_label,
    CARD_VI, AREA_VI, ALLEG_VI, DECLINE, HERMIT_CARD_PUBLIC
)

import constants as C
import random

# Các hàm hỗ trợ giao tiếp frontend


def color_format(str, args, gc):

    # Lấy tất cả phần tử theo tên
    ef = ElementFactory()
    decks = ef.WHITE_DECK.cards + ef.BLACK_DECK.cards + ef.HERMIT_DECK.cards
    cards = [c.title for c in decks]
    shadows = [c.name for c in ef.CHARACTERS if c.alleg == C.Alleg.Shadow]
    hunters = [c.name for c in ef.CHARACTERS if c.alleg == C.Alleg.Hunter]
    neutrals = [c.name for c in ef.CHARACTERS if c.alleg == C.Alleg.Neutral]
    areas = [a.name for a in ef.AREAS]

    # Gán màu và chuyển tên hiển thị sang tiếng Việt
    colors = [C.TEXT_COLORS['server']]
    display_args = []
    for n in args:
        p = []
        if gc:
            p = [pl for pl in gc.players if pl.user_id == n]
        if isinstance(n, int):
            colors.append(C.TEXT_COLORS['number'])
            display_args.append(n)
        elif n in cards:
            card_type = [c for c in decks if c.title == n][0].color.name
            card_color = 'Green' if card_type == 'Hermit' else card_type
            colors.append(C.TEXT_COLORS[card_color])
            display_args.append(card_label(n))
        elif n == 'a Hermit Card' or n == HERMIT_CARD_PUBLIC:
            colors.append(C.TEXT_COLORS['Green'])
            display_args.append(HERMIT_CARD_PUBLIC)
        elif n in shadows or n == 'Shadow':
            colors.append(C.TEXT_COLORS['shadow'])
            display_args.append(alleg_label(n) if n == 'Shadow' else n)
        elif n in hunters or n == 'Hunter':
            colors.append(C.TEXT_COLORS['hunter'])
            display_args.append(alleg_label(n) if n == 'Hunter' else n)
        elif n in neutrals or n == 'Neutral':
            colors.append(C.TEXT_COLORS['neutral'])
            display_args.append(alleg_label(n) if n == 'Neutral' else n)
        elif n in areas:
            colors.append(C.TEXT_COLORS[n])
            display_args.append(area_label(n))
        elif gc and p:
            colors.append(p[0].color)
            display_args.append(n)
        else:
            colors.append(C.TEXT_COLORS['server'])
            display_args.append(n)
        colors.append(C.TEXT_COLORS['server'])

    # Ghép chuỗi
    display_args += ['']
    strings = sum([[s, display_args.pop(0)] for s in str.split('{}')], [])[:-1]

    # Trả về bộ (chuỗi, màu)
    return (strings, colors)

# Các hàm hỗ trợ truy xuất dữ liệu


def get_room_id(rooms, sid):
    candidates = [r for r in rooms.keys() if sid in rooms[r]
                  ['connections'].keys()]
    if not candidates:
        return None
    else:
        return candidates[0]


def get_reserved_words():
    ef = ElementFactory()
    cards = ef.WHITE_DECK.cards + ef.BLACK_DECK.cards + ef.HERMIT_DECK.cards
    reserved = [c.title for c in cards]
    reserved += list(CARD_VI.values())
    reserved += [ch.name for ch in ef.CHARACTERS]
    reserved += [a.name for a in ef.AREAS]
    reserved += list(AREA_VI.values())
    reserved += ["Shadow", "Hunter", "Neutral", "Decline", DECLINE]
    reserved += list(ALLEG_VI.values())
    return reserved


def get_card_by_title(ef, title):
    decks = ef.WHITE_DECK.cards + ef.BLACK_DECK.cards + ef.HERMIT_DECK.cards
    return [c for c in decks if c.title == title][0]


def get_area_by_name(gc, name):
    for z in gc.zones:
        for a in z.areas:
            if a.name == name:
                return a


def get_character_by_name(ef, name):
    return [c for c in ef.CHARACTERS if c.name == name][0]


def get_a_hunter(gc):
    return [p for p in gc.players if p.character.alleg == C.Alleg.Hunter][0]


def get_a_shadow(gc):
    return [p for p in gc.players if p.character.alleg == C.Alleg.Shadow][0]


def get_a_neutral(gc):
    return [p for p in gc.players if p.character.alleg == C.Alleg.Neutral][0]

# Helper functions for unit testing


def answer_sequence(answers):
    def ask_function(x, y, z):
        val = ask_function.sequence.pop(0)
        assert (val in y['options'])
        return {'value': val}
    ask_function.sequence = answers
    return ask_function


def fresh_gc_ef(n_players=random.randint(4, 8)):
    players = [Player("CPU_{}".format(
        i), 'unused', 'unused', True) for i in range(1, n_players + 1)]
    ef = ElementFactory()

    gc = GameContext(
        players=players,
        characters=ef.CHARACTERS,
        black_cards=ef.BLACK_DECK,
        white_cards=ef.WHITE_DECK,
        hermit_cards=ef.HERMIT_DECK,
        areas=ef.AREAS,
        ask_h=lambda x, y, z: {'value': random.choice(y['options'])},
        tell_h=lambda x, y, *z: 0,
        show_h=lambda x, *y: 0,
        update_h=lambda: 0
    )
    return (gc, ef)


def get_game_with_character(name, n_players=random.randint(5, 8)):
    char = None
    gc = None
    ef = None
    while not char:
        gc, ef = fresh_gc_ef(n_players=n_players)
        for p in gc.players:
            if p.character.name == name:
                char = p
    return (gc, ef, char)
