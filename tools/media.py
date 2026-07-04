def calculate_media(media_name, volume):

    volume = float(volume)

    media = {

        "Nutrient Agar": {
            "Peptone": 5,
            "Beef Extract": 3,
            "NaCl": 5,
            "Agar": 15
        },

        "EMB Agar": {
            "Peptone": 10,
            "Lactose": 10,
            "K2HPO4": 2,
            "Eosin": 0.4,
            "Methylene Blue": 0.065,
            "Agar": 15
        }

    }

    result = {}

    for ingredient, value in media[media_name].items():
        result[ingredient] = (value * volume) / 1000

    return result