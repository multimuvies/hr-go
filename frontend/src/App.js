import React, { useState, useEffect } from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Login from "./pages/Login/Login";
import Register from "./pages/Register/Register";
import NotFound from "./pages/404/NotFound";
import Resume from "./pages/Resume/Resume";
import Vacancies from "./pages/Vacancies/Vacancies";
import ChatParsing from "./pages/ChatParsing/ChatParsing";
import UserParsing from "./pages/UserParsing/UserParsing";
import Mailing from "./pages/Mailing/Mailing";
import StatisticsPage from "./pages/Statistic/Statistic";
import Balance from "./pages/Balance/Balance";
import Reset from "./pages/Reset/Reset";
import PrivateRoute from "./components/PrivateRoute/PrivateRoute";
import { jwtDecode } from "jwt-decode";

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(!!localStorage.getItem("access_token"));

  useEffect(() => {
    const checkTokenExpiration = () => {
      const token = localStorage.getItem("access_token");
      if (token) {
        try {
          const { exp } = jwtDecode(token); // Декодируем токен
          if (Date.now() >= exp * 1000) {
            // Если токен истёк
            alert("Сессия завершена. Пожалуйста, войдите снова.");
            localStorage.removeItem("access_token"); // Удаляем токен
            window.location.href = "/"; // Перенаправляем на страницу входа
          }
        } catch (error) {
          console.error("Ошибка декодирования токена:", error);
          localStorage.removeItem("access_token"); // Удаляем токен при ошибке
          window.location.href = "/";
        }
      }
    };

    checkTokenExpiration(); // Проверяем токен при загрузке страницы

    const interval = setInterval(() => {
      checkTokenExpiration(); // Проверяем токен каждые 5 минут
    }, 5 * 60 * 1000);

    return () => clearInterval(interval); // Очищаем интервал при размонтировании
  }, []);

  return (
    <Router>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/register" element={<Register />} />
        <Route path="/reset" element={<Reset />} />

        <Route element={<PrivateRoute isAuthenticated={isAuthenticated} />}>
          <Route path="/resume" element={<Resume />} />
          <Route path="/vacancies" element={<Vacancies />} />
          <Route path="/chat_parsing" element={<ChatParsing />} />
          <Route path="/user_parsing" element={<UserParsing />} />
          <Route path="/mailing" element={<Mailing />} />
          <Route path="/statistic" element={<StatisticsPage />} />
          <Route path="/balance" element={<Balance />} />
        </Route>
        <Route path="*" element={<NotFound />} />
      </Routes>
    </Router>
  );
}


export default App;
