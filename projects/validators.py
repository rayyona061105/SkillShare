import puremagic # Используем чистый импорт
from django.core.exceptions import ValidationError
import os

def validate_file_security(upload):
    # 1. Проверка размера (100 МБ)
    filesize = upload.size
    limit_mb = 100
    if filesize > limit_mb * 1024 * 1024:
        raise ValidationError(f"Максимальный размер файла — {limit_mb} МБ")

    # 2. Проверка расширения
    ext = os.path.splitext(upload.name)[1].lower()
    valid_extensions = ['.pdf', '.doc', '.docx', '.jpg', '.png', '.zip', '.rar']
    if ext not in valid_extensions:
        raise ValidationError(f"Расширение {ext} не поддерживается.")

    # 3. Глубокая проверка содержимого (Puremagic)
    try:
        # Читаем начало файла
        header = upload.read(2048)
        upload.seek(0)

        # Вызываем проверку
        results = puremagic.magic_string(header)
        
        if not results:
            # Если файл пустой или тип совсем неизвестен
            raise ValidationError("Не удалось определить содержимое файла.")

        # Получаем MIME-тип самого вероятного совпадения
        main_type = results[0].mime
        
        allowed_mime_types = [
            'application/pdf',
            'image/jpeg',
            'image/png',
            'application/msword',
            'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'application/zip',
            'application/x-zip-compressed',
            'application/x-rar',
            'application/x-rar-compressed',
            'application/octet-stream'
        ]

        if main_type not in allowed_mime_types:
            raise ValidationError(f"Файл маскируется! Мы определили его как: {main_type}")

    except Exception as e:
        if isinstance(e, ValidationError):
            raise e
        try:
            alt_results = puremagic.from_string(header)
            if alt_results:
                return # Если хоть что-то опознано, пропускаем
        except:
            pass
        raise ValidationError(f"Ошибка анализа: {str(e)}")