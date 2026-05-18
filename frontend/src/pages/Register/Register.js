import React, { useState } from "react";
import axios from "axios"; 
import API_BASE_URL from "../../config";

const Register = () => {
  const [email, setEmail] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [acceptedTerms, setAcceptedTerms] = useState(false);
  const [loading, setLoading] = useState(false); 
  const [error, setError] = useState(""); 

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!acceptedTerms) {
      alert("Вы должны принять условия политики конфиденциальности.");
      return;
    }

    try {
      setLoading(true);
      setError(""); 

  
      const response = await axios.post(`${API_BASE_URL}/user/create/`, {
        email,
        username,
        password,
      });

      console.log("Регистрация успешна:", response.data);
  
      window.location.reload();
      window.location.href = "/";
    } catch (error) {
      console.error("Ошибка регистрации:", error);
      setError(
        error.response?.data?.message || "Не удалось зарегистрироваться. Попробуйте снова."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <div style={styles.container}>
        <div style={styles.formContainer}>
          <h2 style={styles.title}>Зарегистрироваться</h2>
          <form onSubmit={handleSubmit} style={styles.form}>
            <div style={styles.inputGroup}>
              <label htmlFor="email" style={styles.label}>
                Почта
              </label>
              <input
                type="email"
                id="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                style={styles.input}
                placeholder="Введите почту"
                required
              />
            </div>
            <div style={styles.inputGroup}>
              <label htmlFor="username" style={styles.label}>
                Имя пользователя
              </label>
              <input
                type="username"
                id="username"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                style={styles.input}
                placeholder="Введите имя пользователя"
                required
              />
            </div>
            <div style={styles.inputGroup}>
              <label htmlFor="password" style={styles.label}>
                Пароль
              </label>
              <input
                type="password"
                id="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                style={styles.input}
                placeholder="Введите пароль"
                required
              />
            </div>
            <div style={styles.checkboxGroup}>
              <input
                type="checkbox"
                id="terms"
                checked={acceptedTerms}
                onChange={() => setAcceptedTerms(!acceptedTerms)}
                style={styles.checkbox}
              />
              <label htmlFor="terms" style={styles.checkboxLabel}>
                Я принимаю условия{" "}
                <a href="/" style={styles.link}>
                  политики конфиденциальности
                </a>
              </label>
            </div>
            {error && <p style={styles.error}>{error}</p>}
            <button type="submit" style={styles.button} disabled={loading}>
              {loading ? "Регистрация..." : "Зарегистрироваться"}
            </button>
            <div style={styles.footer}>
              <p style={styles.text}>Уже есть аккаунт?</p>
              <a href="/" style={styles.link}>
                Войти
              </a>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

const styles = {
  container: {
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    height: "100vh",
    backgroundColor: "#f4f4f4",
    fontFamily: "ManropeRegular"
  },
  formContainer: {
    backgroundColor: "#fff",
    borderRadius: "10px",
    padding: "40px",
    width: "400px",
    boxShadow: "0px 4px 10px rgba(0, 0, 0, 0.1)",
    textAlign: "center",
  },
  logo: {
    color: "#007BFF",
    fontSize: "24px",
    fontWeight: "bold",
    marginBottom: "20px",
  },
  title: {
    fontSize: "20px",
    fontWeight: "600",
    marginBottom: "20px",
  },
  form: {
    width: "100%",
  },
  inputGroup: {
    marginBottom: "20px",
  },
  label: {
    display: "block",
    fontSize: "14px",
    fontWeight: "500",
    marginBottom: "8px",
    textAlign: "left",
  },
  input: {
    width: "100%",
    padding: "10px",
    borderRadius: "5px",
    border: "1px solid #ced4da",
    fontSize: "14px",
    outline: "none",
    boxSizing: "border-box",
  },
  checkboxGroup: {
    display: "flex",
    alignItems: "center",
    marginBottom: "20px",
  },
  checkbox: {
    marginRight: "10px",
  },
  checkboxLabel: {
    fontSize: "14px",
    color: "#6c757d",
  },
  link: {
    color: "#007BFF",
    textDecoration: "none",
    marginLeft: "5px",
  },
  button: {
    width: "100%",
    padding: "10px",
    backgroundColor: "#007BFF",
    border: "none",
    color: "#fff",
    borderRadius: "5px",
    fontSize: "16px",
    fontWeight: "600",
    cursor: "pointer",
  },
  footer: {
    marginTop: "20px",
  },
  text: {
    fontSize: "14px",
    color: "#6c757d",
  },
};

export default Register;
