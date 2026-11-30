# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 11:02:53 2026

@author: shama
"""

def print_players(players_dict):
    print(f"{'Player Name':<15} {'Batting Avg':>12}")
    print("-" * 28)
    for name, avg in players_dict.items():
        print(f"{name:<15} {avg:>12.3f}")


players = {
    "Soto": 0.288,
    "Judge": 0.322,
    "Ohtani": 0.310,
    "Betts": 0.289,
    "Freeman": 0.282,
    "Harper": 0.285,
    "Guerrero": 0.323,
    "Ramirez": 0.279,
    "Witt": 0.332,
    "Henderson": 0.281,
}

print_players(players)