import aiohttp
import random

class Pokemon:
    pokemons = {}

    def __init__(self, owner, pokemon_name=None):
        self.owner = owner
        self.name = pokemon_name or random.choice(
            ["pikachu", "charmander", "squirtle", "bulbasaur"]
        )
        self.id = None
        self.types = []
        self.abilities = []
        self.stats = {}
        self.image_url = None
        self.level = 1

        Pokemon.pokemons[owner] = self

    async def fetch_data(self):
        """API'den Pokémon bilgilerini çek"""
        url = f"https://pokeapi.co/api/v2/pokemon/{self.name.lower()}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    return False
                data = await resp.json()

                self.id = data["id"]
                self.types = [t["type"]["name"] for t in data["types"]]
                self.abilities = [a["ability"]["name"] for a in data["abilities"]]
                self.stats = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
                self.image_url = data["sprites"]["front_default"]
                return True

    async def info(self):
        """Pokémon hakkında bilgi döndür"""
        types_str = ", ".join(self.types) if self.types else "Bilinmiyor"
        abilities_str = ", ".join(self.abilities) if self.abilities else "Bilinmiyor"

        return (
            f"👤 Sahibi: {self.owner}\n"
            f"📛 İsim: {self.name.capitalize()} (ID: {self.id})\n"
            f"🔢 Level: {self.level}\n"
            f"🔥 Tip: {types_str}\n"
            f"✨ Yetenekler: {abilities_str}\n"
            f"⚔️ İstatistikler: {self.stats}"
        )

    async def show_img(self):
        """Pokémon'un görsel URL'sini döndür"""
        return self.image_url

    def level_up(self):
        """Pokémon'u seviye atlat"""
        self.level += 1
        return f"{self.name.capitalize()} seviye atladı! Yeni seviye: {self.level}"

    def change_hp(self, new_hp):
        """HP değerini güncelle"""
        if "hp" in self.stats:
            self.stats["hp"] = new_hp
            return f"{self.name.capitalize()} HP güncellendi: {new_hp}"
        return "HP bilgisi bulunamadı!"
