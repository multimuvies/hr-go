import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000/", // Укажи URL бэкенда "http://localhost:5000/api"
  headers: {
    "Content-Type": "application/json",
  },
});

// Интерсептор для автоматической подстановки токена
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("access_token"); // Берем токен из LocalStorage
    if (token) {
      config.headers.Authorization = `Bearer ${token}`; // Добавляем токен в заголовки
    }
    return config;
  },
  (error) => {
    return Promise.reject(error); // Обрабатываем ошибки запроса
  }
)

// Интерсептор для обработки ошибок ответов
api.interceptors.response.use(
  (response) => response, // Если запрос успешен, просто возвращаем ответ
  (error) => {
    if (error.response && error.response.status === 401) {
      // Например, если токен истек или пользователь не авторизован
      console.error("Ошибка авторизации. Пожалуйста, войдите снова.");
      // Логика для выхода или перенаправления на страницу логина
      window.location.href = "/login";
    }
    return Promise.reject(error); // Пробрасываем ошибку дальше
  }
);

export default api;
