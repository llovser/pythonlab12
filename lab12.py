from PIL import Image, ImageDraw, ImageFont

def load_image(path):
    try:
        img = Image.open(path)
        return img
    except Exception as e:
        print(f"Помилка завантаження зображення: {e}")
        return None

def resize_image(img, new_size):
    return img.resize(new_size)

def crop_image(img, coordinates):
    return img.crop(coordinates)

def add_text(img, text, position, font_size=20, color=(255, 255, 255)):
    try:
        draw = ImageDraw.Draw(img)
        font = ImageFont.truetype("arial.ttf", font_size)
        draw.text(position, text, fill=color, font=font)
        return img
    except Exception as e:
        print(f"Помилка додавання тексту: {e}")
        return img

def create_collage(image_paths, output_path, grid_size=(2, 2)):
    images = [load_image(path) for path in image_paths]
    images = [img for img in images if img is not None]

    if not images:
        print("Немає зображень для колажу.")
        return

    rows, cols = grid_size
    width = max(img.width for img in images)
    height = max(img.height for img in images)

    collage = Image.new('RGB', (cols * width, rows * height))

    for i, img in enumerate(images):
        if i >= rows * cols:
            break
        row = i // cols
        col = i % cols
        collage.paste(img, (col * width, row * height))

    collage.save(output_path)
    print(f"Колаж збережено у {output_path}")

def save_image(img, output_path):
    try:
        img.save(output_path)
        print(f"Зображення збережено у {output_path}")
    except Exception as e:
        print(f"Помилка збереження: {e}")

def main():
    print("Ласкаво просимо до програми створення листівок та колажів!")
    while True:
        print("\nОберіть опцію:")
        print("1. Створити листівку")
        print("2. Створити колаж")
        print("3. Вийти")
        choice = input("Ваш вибір: ")

        if choice == '1':
            path = input("Введіть шлях до зображення: ")
            img = load_image(path)
            if img is None:
                continue

            action = input("Обрізати зображення? (y/n): ")
            if action.lower() == 'y':
                left = int(input("Ліва межа: "))
                top = int(input("Верхня межа: "))
                right = int(input("Права межа: "))
                bottom = int(input("Нижня межа: "))
                img = crop_image(img, (left, top, right, bottom))

            action = input("Змінити розмір? (y/n): ")
            if action.lower() == 'y':
                width = int(input("Ширина: "))
                height = int(input("Висота: "))
                img = resize_image(img, (width, height))

            text = input("Введіть текст для листівки: ")
            x = int(input("Позиція X: "))
            y = int(input("Позиція Y: "))
            font_size = int(input("Розмір шрифту: "))
            img = add_text(img, text, (x, y), font_size)

            output_path = input("Шлях для збереження: ")
            save_image(img, output_path)

        elif choice == '2':
            paths = input("Введіть шляхи до зображень (через кому): ").split(',')
            paths = [p.strip() for p in paths]
            output_path = input("Шлях для збереження колажу: ")
            create_collage(paths, output_path)

        elif choice == '3':
            break

        else:
            print("Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    main()