from blog.models import Article

def run():
    for i in range(5, 15):
        article = Article(
            title=f"Article N° {i}",
            desc=f"Description article N° {i}",
            # image = ??? (voir plus bas)
        )
        article.save()
    print("Opération réussie !")