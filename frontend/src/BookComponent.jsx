export default ({ books }) => {
  return (
    <>
      <div className="parent" id="parent">
        {books.length == 0 ? (
          <h1 className="no-books">No books found</h1>
        ) : (
          books.map((book) => {
            return (
              <div class="list-parent" key={book.id}>
                <ul className="list">
                  <li>{book.id}</li>
                  <li>{book.name}</li>
                  <li>{book.author}</li>
                  <li>{book.publisher}</li>
                </ul>
              </div>
            );
          })
        )}
      </div>
    </>
  );
};
