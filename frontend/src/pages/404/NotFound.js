import React from "react";

const NotFound = () => {
  return (
    <div style={styles.container}>
      <h1 style={styles.title}>404</h1>
      <p style={styles.text}>Страница не найдена</p>
      <p style={styles.text}> <a href="\" style={styles.link}>Вернуться назад</a></p>
    </div>
  );
};

const styles = {
  container: {
    display: "flex",
    flexDirection: "column",
    justifyContent: "center",
    alignItems: "center",
    height: "100vh",
    backgroundColor: "#F8F8F8",
    fontFamily: "ManropeRegular"
  },
  title: {
    fontSize: "120px",
    fontWeight: "bold",
    color: "#004FFF",
  },
  text: {
    fontSize: "25px",
    color: "#004FFF",
  },
  link:{
    marginBlockStart: "0",
    textDecoration: "none",
    padding: "10px 20px",
    fontSize: "16px",
    color: "#FFF",
    backgroundColor: "#004FFF",
    border: "none",
    borderRadius: "5px",
    cursor: "pointer",
  }
};

export default NotFound;
