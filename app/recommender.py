
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.schemas import (
    Product,
    MenuPreference,
    RecommendedProduct
)


def recommend_menu(
    products: list[Product],
    preference: MenuPreference,
    limit: int = 5
) -> list[RecommendedProduct]:

    # 1. Pilih produk yang tersedia
    candidates = [
        product
        for product in products
        if product.available
    ]

    # 2. Filter berdasarkan kategori
    if preference.category:
        selected_category = preference.category.strip().lower()

        candidates = [
            product
            for product in candidates
            if product.category.strip().lower()
            == selected_category
        ]

    # 3. Filter berdasarkan harga minimum
    if preference.min_price is not None:
        candidates = [
            product
            for product in candidates
            if product.price >= preference.min_price
        ]

    # 4. Filter berdasarkan harga maksimum
    if preference.max_price is not None:
        candidates = [
            product
            for product in candidates
            if product.price <= preference.max_price
        ]

    # Jika tidak ada produk yang cocok
    if not candidates:
        return []

    # 5. Gabungkan karakteristik produk
    product_features = []

    for product in candidates:
        text = (
            f"{product.category} "
            f"{product.taste} "
            f"{product.description}"
        )

        product_features.append(text.lower())

    # 6. Buat teks preferensi customer
    preference_text = (
        f"{preference.category or ''} "
        f"{preference.taste or ''}"
    ).strip().lower()

    # 7. Hitung kemiripan dengan TF-IDF
    if preference_text:
        vectorizer = TfidfVectorizer()

        all_texts = product_features + [preference_text]

        vectors = vectorizer.fit_transform(all_texts)

        product_vectors = vectors[:-1]
        preference_vector = vectors[-1]

        similarity_scores = cosine_similarity(
            preference_vector,
            product_vectors
        )[0]

    else:
        similarity_scores = [0.0] * len(candidates)

    # 8. Gabungkan produk dan skor
    scored_products = list(
        zip(candidates, similarity_scores)
    )

    # 9. Urutkan berdasarkan skor tertinggi
    scored_products.sort(
        key=lambda item: item[1],
        reverse=True
    )

    # 10. Buat hasil rekomendasi
    recommendations = []

    for product, score in scored_products[:limit]:

        reasons = []

        if preference.category:
            reasons.append(
                "sesuai dengan kategori yang kamu pilih"
            )

        if preference.taste:
            product_text = (
                product.taste + " " + product.description
            ).lower()

            if preference.taste.strip().lower() in product_text:
                reasons.append(
                    "memiliki rasa yang kamu sukai"
                )

        if (
            preference.min_price is not None
            or preference.max_price is not None
        ):
            reasons.append(
                "sesuai dengan budget kamu"
            )

        if reasons:
            reason = ", ".join(reasons).capitalize() + "."
        else:
            reason = "Menu ini tersedia di TAP JAYA."

        recommendation = RecommendedProduct(
            product_id=product.id,
            name=product.name,
            category=product.category,
            price=product.price,
            score=round(float(score), 4),
            reason=reason
        )

        recommendations.append(recommendation)

    return recommendations
