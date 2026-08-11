from app.retrieval import simple_retrieve


def test_password_reset_retrieval():

    docs = simple_retrieve(
        query="I forgot my password",
        category="account",
        top_k=1
    )

    assert len(docs) == 1
    assert docs[0]["category"] == "account"
    assert docs[0]["title"] == "Password reset"