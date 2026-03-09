# 🔐 PasswordShield

PasswordShield is a Python tool that analyzes the strength of a password and estimates how difficult it would be to crack.

The program evaluates password security based on length, character diversity, and complexity. It also provides a strength score, visual strength bar, improvement tips, and an estimated time required for a brute-force attack.

---

## 🚀 Features

* Password strength classification (Weak, Medium, Strong, Very Strong)
* Security score from **0 to 10**
* Visual strength bar in the terminal
* Password improvement suggestions
* Probability estimation of password cracking
* Estimated brute-force attack time

---

## 🧠 How It Works

The program analyzes the password using several factors:

* Password length
* Uppercase and lowercase letters
* Numbers
* Special characters
* Number of unique characters
* Possible combination calculations

Using these values, it estimates the total number of possible combinations and calculates how long it might take to break the password assuming **1 billion attempts per second**.

---

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/passwordshield.git
```

Enter the project folder:

```bash
cd passwordshield
```

Run the program:

```bash
python senha_detector.py
```

---

## 📊 Example Output

```
Digite sua senha: MyStrongPass123!

A força da sua senha é: Muito Forte

Sua senha tem uma pontuação de: 9/10

Barra de força da senha:
[█████████-]

A probabilidade de quebra da sua senha é: 0.0000000001

Tempo estimado para quebra da senha:
Bilhões de anos
```

---

## 🔒 Security Note

This project is for **educational purposes only** and demonstrates basic password strength analysis techniques.

---

## 👨‍💻 Author

Developed as a Python learning project focused on **cybersecurity concepts and password protection**.
