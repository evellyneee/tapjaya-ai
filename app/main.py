
from fastapi import FastAPI, HTTPException

from app.schemas import (
    RecommendationRequest,
    RecommendationResponse
)

from app.recommender import recommend_menu


app = FastAPI(
    title="TAP JAYA AI Recommendation",
    description=(
        "Sistem rekomendasi menu TAP JAYA "
        "menggunakan Content-Based Filtering"
    ),
    version="1.0.0"
)


# Endpoint untuk memeriksa server
@app.get("/")
def home():
    return {
        "success": True,
        "message": "TAP JAYA AI berhasil dijalankan!"
    }


# Endpoint rekomendasi menu
@app.post(
    "/recommendations",
    response_model=RecommendationResponse
)
def get_recommendations(
    request: RecommendationRequest
):

    preference = request.preference

    # Validasi rentang harga
    if (
        preference.min_price is not None
        and preference.max_price is not None
        and preference.min_price > preference.max_price
    ):
        raise HTTPException(
            status_code=400,
            detail="Harga minimum tidak boleh melebihi maksimum"
        )

    # Jalankan algoritma
    results = recommend_menu(
        products=request.products,
        preference=preference,
        limit=5
    )

    # Kembalikan hasil
    return RecommendationResponse(
        success=True,
        total=len(results),
        recommendations=results
    )
