from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

movies = [
    # ---- Bollywood ----
    {"title": "3 Idiots", "genre": "comedy", "poster": "https://th.bing.com/th/id/OIP.BA71yezy60rc2eHnbTqFcQHaKk?w=123&h=180&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Hera Pheri", "genre": "comedy", "poster": "https://th.bing.com/th/id/OIP.7HoZbMqEHcj0JO-5m7HZ1wHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Munna Bhai M.B.B.S.", "genre": "comedy", "poster": "https://th.bing.com/th/id/OIP.hkf4AFDjlootbRslDcen5wHaLH?w=115&h=180&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Dangal", "genre": "drama", "poster": "https://image.tmdb.org/t/p/w500/xnqSb7F7vG1z4GJ4qKp0hZ1uuXP.jpg"},
    {"title": "RRR", "genre": "action", "poster": "https://image.tmdb.org/t/p/w500/wE0I6efAW4cDDmZQWtwZMOW44EJ.jpg"},
    {"title": "Kantara", "genre": "drama", "poster": "https://th.bing.com/th/id/OIP.Am4rOC33neyGVUTXq5134AHaKb?w=188&h=265&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "KGF Chapter 1", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.D7XB2_G3hGZ_F7E0AqOJpwAAAA?w=188&h=251&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "KGF Chapter 2", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.gYPWFgw0NhdUrM2XdY-EWAHaLH?w=123&h=185&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Jawan", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.XBmcgoV1_7KJFKo_1Yb2WwHaKX?w=188&h=263&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Pathaan", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.3dErbj2pyzbYY-7_GA91PwHaJ4?w=188&h=251&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Drishyam", "genre": "crime", "poster": "https://th.bing.com/th/id/OIP.5bp5UB65JqV35ja8jEfsPgHaKs?w=188&h=272&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Drishyam 2", "genre": "crime", "poster": "https://th.bing.com/th/id/OIP.nvtF4mnj_hAsnYPZzlr_RAHaJQ?w=157&h=196&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Zindagi Na Milegi Dobara", "genre": "romance", "poster": "https://th.bing.com/th/id/OIP.0vWf9T8DeBBHp7t0dPzTjQHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Yeh Jawaani Hai Deewani", "genre": "romance", "poster": "https://th.bing.com/th/id/OIP.Qz1GkRAiWsLlTIyS3kc_xgHaKu?w=188&h=272&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Bahubali: The Beginning", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.9gHdt2t_X1HbQ4cdK52XEgHaKt?w=188&h=272&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Bahubali: The Conclusion", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.jiQ_-gO9p1_HUz-6Az4AygHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Kabir Singh", "genre": "romance", "poster": "https://th.bing.com/th/id/OIP.ufdqX6IbJuCv2jki7OEVrgHaKt?w=120&h=180&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Barfi!", "genre": "comedy", "poster": "https://th.bing.com/th/id/OIP.UGQcIe4Em-igWrMHlXE35QHaLF?w=188&h=281&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},

    # ---- South Indian ----
    {"title": "Vikram", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.8AoKpvQuWMpSPfngRM-ZCQHaLP?w=188&h=287&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Leo", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.uTWu7IwEXgN9AYTVfP4clQHaLQ?w=188&h=287&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Master", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.ewfwAJYhfAt68GnACahcbwHaJ4?w=188&h=251&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Maharaja", "genre": "crime", "poster": "https://th.bing.com/th/id/OIP.A2xj-i29frQdjTGmPmEhWgHaJQ?w=130&h=180&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Super Deluxe", "genre": "drama", "poster": "https://th.bing.com/th/id/OIP.ZEuDSqCjob3QPaMYqzbWegHaKl?w=188&h=268&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Vada Chennai", "genre": "crime", "poster": "https://th.bing.com/th/id/OIP.8Ctld7zvAM4h7iE69nGWzQHaKG?w=188&h=257&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Soorarai Pottru", "genre": "drama", "poster": "https://th.bing.com/th/id/OIP.kXyF8H5Cf1jZK2CeADfX2QHaLP?w=188&h=287&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Pushpa: The Rise", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.mqnNKFiKmVmgdWwgcQnGSAHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},

    # ---- Hollywood ----
    {"title": "Inception", "genre": "sci-fi", "poster": "https://th.bing.com/th/id/OIP.iSwvnr8bghWs_paYbuX6ywHaLj?w=188&h=293&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Interstellar", "genre": "sci-fi", "poster": "https://th.bing.com/th/id/OIP.aQHX3A1wOkGE-4-MWO-tGQHaK0?w=188&h=276&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "The Dark Knight", "genre": "crime", "poster": "https://th.bing.com/th/id/OIP.GAZoqM3cIPeL0Fkkp0EYFAHaL1?w=188&h=302&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "The Matrix", "genre": "sci-fi", "poster": "https://th.bing.com/th/id/OIP.1g0pbGLcdUR7uv7WJFHyRgHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Avengers: Endgame", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.6VWhpHAryj6k2kSJjuhy3QHaK9?w=188&h=279&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Avatar", "genre": "sci-fi", "poster": "https://th.bing.com/th/id/OIP.NqFYgMiuHbc_byT2CPCHAgHaJ8?w=188&h=253&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Avatar: The Way of Water", "genre": "sci-fi", "poster": "https://th.bing.com/th/id/OIP.u8ve6HPhzmUP_8KYPWENrwHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "John Wick", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.60yExjOgf1w66OJh5nXSBAHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "John Wick 2", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.w_bXHaN6swVtk5jSzfZVEAHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "John Wick 3", "genre": "action", "poster": "https://th.bing.com/th/id/OIP.mzfkibHKTTczihzHc4PFKwHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Titanic", "genre": "romance", "poster": "https://th.bing.com/th/id/OIP.2pC2ibB22ibCK5QzGoEcowHaK5?w=188&h=277&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "La La Land", "genre": "romance", "poster": "https://th.bing.com/th/id/OIP.A50ToYFonXKzJ9p9lpi2VAHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "It", "genre": "horror", "poster": "https://th.bing.com/th/id/OIP.JsH5RwCYjGla2lU5cgSzWgHaKe?w=188&h=266&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "It Chapter Two", "genre": "horror", "poster": "https://th.bing.com/th/id/OIP.JsH5RwCYjGla2lU5cgSzWgHaKe?w=188&h=266&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Annabelle", "genre": "horror", "poster": "https://th.bing.com/th/id/OIP.AEoZhrggVGRdvfhIHPMBAgHaLH?w=188&h=282&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Conjuring 2", "genre": "horror", "poster": "https://th.bing.com/th/id/OIP.NWjTRCZLaXMmmThpo8TblAHaLk?w=188&h=293&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "The Nun", "genre": "horror", "poster": "https://th.bing.com/th/id/OIP.MWEwdV3UoR5y4KXu7-uCtAHaKe?w=188&h=266&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Joker", "genre": "crime", "poster": "https://th.bing.com/th/id/OIP.4SzxxHd6AhrJIjmE39oKZwHaKe?w=188&h=266&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Fight Club", "genre": "drama", "poster": "https://image.tmdb.org/t/p/w500/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg"},
    {"title": "The Shawshank Redemption", "genre": "drama", "poster": "https://th.bing.com/th/id/OIP.u8e2FsUCNvv97RaJWblCeQHaLD?w=188&h=281&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "The Godfather", "genre": "crime", "poster": "https://th.bing.com/th/id/OIP.BV6gCt1rwqEmjRnWZ-sdPAHaLK?w=188&h=283&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
    {"title": "Oppenheimer", "genre": "drama", "poster": "https://th.bing.com/th/id/OIP.175Y8krHwMQ1DGR0eeDHfwHaJd?w=188&h=240&c=7&r=0&o=7&dpr=1.4&pid=1.7&rm=3"},
]

# ------------------ ROUTES ------------------
@app.route("/movies")
def get_movies():
    return jsonify(movies)

@app.route("/recommend")
def recommend():
    genres_param = request.args.get("genres")
    if not genres_param:
        return jsonify([])

    genres = [g.strip().lower() for g in genres_param.split(",")]
    result = [m for m in movies if m["genre"].lower() in genres]
    return jsonify(result)

@app.route("/ai-recommend", methods=["POST"])
def ai_recommend():
    data = request.json
    query = data.get("query", "").lower()
    if not query:
        return jsonify({"recommendation": []})

    # Simple AI logic: return 5 random movies containing the keyword in genre/title
    filtered = [m for m in movies if query in m["genre"].lower() or query in m["title"].lower()]
    if not filtered:
        filtered = random.sample(movies, min(5, len(movies)))  # fallback random movies
    else:
        filtered = filtered[:5]  # max 5 recommendations

    return jsonify({"recommendation": filtered})


if __name__ == "__main__":
    app.run(debug=True)
