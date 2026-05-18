import React, { useState } from "react";
import axios from "axios";
import qs from "qs";
import API_BASE_URL from "../../config";

const Login = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false); 
  const [error, setError] = useState(""); 

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(""); 
    setLoading(true); 
  
    try {
      const response = await axios.post(`${API_BASE_URL}/auth/login/`, qs.stringify({
        username: email,
        password,
      }), {
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded' 
        }
      });

      const { access_token, refresh_token, token_type } = response.data;

      localStorage.setItem("access_token", access_token);
      localStorage.setItem("refresh_token", refresh_token);
      localStorage.setItem("token_type", token_type);
  
      window.location.reload();
      console.log("Токен сохранен:", access_token);
  
      window.location.href = "/vacancies";
    } catch (err) {
      console.error("Ошибка входа:", err);
      setError(
        err.response?.data?.error || "Не удалось войти. Проверьте данные и попробуйте снова."
      );
    } finally {
      setLoading(false); 
    }
  };
  

  return (
    <div>
      <div style={styles.container}>
        <div style={styles.formContainer}>
          <h2 style={styles.title}>Войти</h2>
          <p style={styles.subtitle}>Добро пожаловать! Пожалуйста, введите свои данные.</p>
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
            <div style={styles.links}>
              <a href="/reset" style={styles.link}>
                Забыли пароль?
              </a>
            </div>
            {error && <p style={styles.error}>{error}</p>}
            <button type="submit" style={styles.button} disabled={loading}>
              {loading ? "Входим..." : "Войти"}
            </button>
            <div style={styles.footer}>
              <p style={styles.text}>У вас ещё нет аккаунта?</p>
              <a href="/register" style={styles.registerLink}>
                Зарегистрироваться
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
    marginBottom: "10px",
  },
  subtitle: {
    fontSize: "14px",
    color: "#6c757d",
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
  buttonHover: {
    backgroundColor: "#0056b3",
  },
  links: {
    display: "flex",
    justifyContent: "flex-end",
    marginBottom: "20px",
  },
  link: {
    fontSize: "14px",
    color: "#007BFF",
    textDecoration: "none",
  },
  footer: {
    marginTop: "20px",
  },
  text: {
    fontSize: "14px",
    color: "#6c757d",
  },
  registerLink: {
    color: "#007BFF",
    textDecoration: "none",
    fontWeight: "600",
    marginLeft: "5px",
  },
};

export default Login;
