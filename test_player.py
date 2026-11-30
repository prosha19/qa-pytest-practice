import pytest
from player import Player

@pytest.fixture
def hero():
    p=Player()
    p.add_item("potion")
    yield p
    p.inventory.clear()

def test_new_player_fullhp(hero):
    assert hero.hp == 100

def test_player_dead(hero):
    hero.take_damage(500)
    assert hero.is_dead()
    
def test_hero_potion(hero):
    assert "potion" in hero.inventory
    
def test_negative_damage_is_rejected(hero):
    with pytest.raises(ValueError):
        hero.take_damage(-5)