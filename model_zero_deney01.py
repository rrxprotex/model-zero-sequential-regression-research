"""
MODEL ZERO — Deney 01
Aşamalı regresyon: İlk modelin öğrendiklerini devralıp genişleten ikinci model.

Gereksinim: Python 3.9+
Harici paket gerekmez.

Çalıştırma:
    python model_zero_deney01.py

Sentetik veri:
    y = 3*x + 5 + 2*x^2

Model 1:
    y_hat_1 = u1*t + b1

Model 2:
    y_hat_2 = u2*t + b2 + a*t^2

Burada t=x/10 sayısal kararlılık için ölçeklenmiş girdidir.
Model 2, Model 1'in u1 ve b1 parametreleriyle başlar; sonra u, b ve
yeni a parametresini birlikte eğitir. Böylece eski bilgi başlangıç noktası
olarak kullanılır ama yeni öğrenme gerektiğinde eski ağırlıklar da ayarlanabilir.
"""

from math import isfinite


def mse(actual, predicted):
    return sum((a - p) ** 2 for a, p in zip(actual, predicted)) / len(actual)


def train_linear(xs, ys, learning_rate=0.05, epochs=20_000):
    """y_hat = u*t + b"""
    u, b = 0.0, 0.0
    n = len(xs)

    for _ in range(epochs):
        du = db = 0.0
        for t, y in zip(xs, ys):
            error = (u * t + b) - y
            du += 2.0 * error * t / n
            db += 2.0 * error / n
        u -= learning_rate * du
        b -= learning_rate * db

        if not (isfinite(u) and isfinite(b)):
            raise ArithmeticError("Model 1 kararsızlaştı; öğrenme oranını azaltın.")
    return u, b


def train_inherited_quadratic(xs, ys, inherited_u, inherited_b,
                              learning_rate=0.05, epochs=40_000):
    """
    Model 2: y_hat = u*t + b + a*t^2
    Başlangıç: u=inherited_u, b=inherited_b, a=0.
    Üç parametre de birlikte güncellenir.
    """
    u, b, a = inherited_u, inherited_b, 0.0
    n = len(xs)

    for _ in range(epochs):
        du = db = da = 0.0
        for t, y in zip(xs, ys):
            prediction = u * t + b + a * (t ** 2)
            error = prediction - y
            du += 2.0 * error * t / n
            db += 2.0 * error / n
            da += 2.0 * error * (t ** 2) / n

        u -= learning_rate * du
        b -= learning_rate * db
        a -= learning_rate * da

        if not all(isfinite(v) for v in (u, b, a)):
            raise ArithmeticError("Model 2 kararsızlaştı; öğrenme oranını azaltın.")
    return u, b, a


def main():
    train_x = [1, 2, 3, 4, 5, 6, 7, 8]
    test_x = [9, 10]

    def true_function(x):
        return 3.0 * x + 5.0 + 2.0 * (x ** 2)

    train_y = [true_function(x) for x in train_x]
    test_y = [true_function(x) for x in test_x]

    # Ölçekleme: x=1..10 yerine t=0.1..1.0 kullanılır.
    train_t = [x / 10.0 for x in train_x]
    test_t = [x / 10.0 for x in test_x]

    print("=" * 70)
    print("MODEL ZERO — DENEY 01: ÖĞRENİLMİŞ BİLGİYİ DEVRALMA")
    print("=" * 70)
    print("Sentetik veri kuralı: y = 3*x + 5 + 2*x^2")
    print("Eğitim x değerleri: 1..8 | Test x değerleri: 9, 10")

    # 1) İlk model yalnızca doğrusal ilişkiyi öğrenir.
    u1, b1 = train_linear(train_t, train_y)
    pred1_train = [u1 * t + b1 for t in train_t]
    pred1_test = [u1 * t + b1 for t in test_t]

    # 2) İkinci model, ilk modelin öğrendiği parametreleri devralır.
    #    Yeni özellik t^2 eklenir. Başlangıçta a=0'dır.
    u2, b2, a2 = train_inherited_quadratic(train_t, train_y, u1, b1)
    pred2_train = [u2 * t + b2 + a2 * (t ** 2) for t in train_t]
    pred2_test = [u2 * t + b2 + a2 * (t ** 2) for t in test_t]

    # Ölçeklenmiş katsayıları x cinsinden de göster:
    # u*(x/10) + a*(x/10)^2 = (u/10)*x + (a/100)*x^2
    print("\n--- Öğrenilen parametreler ---")
    print(f"Model 1: u1={u1:.6f}, b1={b1:.6f}")
    print("Model 2 başlangıçta Model 1'in u1 ve b1 değerlerini devraldı.")
    print(f"Model 2 son: u2={u2:.6f}, b2={b2:.6f}, a2={a2:.6f}")
    print("\nModel 2'nin x cinsinden yaklaşık denklemi:")
    print(f"y_hat = {u2/10:.4f}*x + {b2:.4f} + {a2/100:.4f}*x^2")

    print("\n--- Eğitim verisi ---")
    print(f"{'x':>4} {'gerçek y':>12} {'Model 1':>12} {'Model 2':>12}")
    for x, y, p1, p2 in zip(train_x, train_y, pred1_train, pred2_train):
        print(f"{x:>4} {y:>12.3f} {p1:>12.3f} {p2:>12.3f}")

    print("\n--- Görülmemiş test verisi ---")
    print(f"{'x':>4} {'gerçek y':>12} {'Model 1':>12} {'Model 2':>12}")
    for x, y, p1, p2 in zip(test_x, test_y, pred1_test, pred2_test):
        print(f"{x:>4} {y:>12.3f} {p1:>12.3f} {p2:>12.3f}")

    print("\n--- Hata karşılaştırması (MSE; düşük daha iyi) ---")
    print(f"Model 1 eğitim MSE: {mse(train_y, pred1_train):.8f}")
    print(f"Model 2 eğitim MSE: {mse(train_y, pred2_train):.8f}")
    print(f"Model 1 test   MSE: {mse(test_y, pred1_test):.8f}")
    print(f"Model 2 test   MSE: {mse(test_y, pred2_test):.8f}")

    print("\n--- Ne oldu? ---")
    print("1) Model 1 doğrusal bir ilişki öğrendi.")
    print("2) Model 2, Model 1'in öğrendiği iki parametreyle başlatıldı.")
    print("3) Model 2'ye yeni t^2 özelliği eklendi.")
    print("4) Model 2, devraldığı parametreleri de gerektiğinde güncelleyerek")
    print("   yeni ilişkiyi öğrendi. Bu, yalnızca tahminleri bias yapmak değildir.")
    print("\nDeney sınırı: Bu küçük bir regresyon demosudur; Transformer/LLM değildir.")


if __name__ == "__main__":
    main()
