import { useState, useEffect } from "react";
import "./App.css";
import BookComponent from "./BookComponent";

export default function App() {
  const URL = "http://localhost:8000/books";

  const [books, setBooks] = useState([]);
  const [loading, setloading] = useState(true);

  const getBooks = async () => {
    try {
      const response = await fetch(URL, {
        method: "GET",
      });
      setBooks(await response.json());
      setloading(false);
    } catch (error) {
      console.error(error);
    }
  };

  // useEffect(() => {
  //   getBooks();
  // }, []);

  return (
    <>
      {loading ? (
        <>
          <div className="loader"></div>
          <div style={{ textAlign: "center" }}>
            <button onClick={getBooks}>Load Books</button>
          </div>
        </>
      ) : (
        <BookComponent books={books} />
      )}
    </>
  );
}
