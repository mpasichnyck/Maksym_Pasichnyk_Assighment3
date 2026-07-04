book_profile = {"title": "Основи програмування", "author": "Іван Петренко",
"year": 2023,"publisher_info": {"name": "Наукова думка","city": "Київ",}}
name_book=book_profile["title"]
author_book=book_profile["author"]
publisher_name_book=book_profile["publisher_info"]["name"]
author_name=author_book[0:4]+"a"
author_second_name=author_book[4:].replace("о","а")
print(f"Книга '{name_book}' автора {author_name}{author_second_name} була видана у місті {book_profile["publisher_info"]["city"]} ")
if "year" in book_profile.keys():
    print(book_profile["year"])
else:
    print("Рік видання невідомий")