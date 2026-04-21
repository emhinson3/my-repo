// Emerson Hinson

var sol =
   [[0, 7, 0, 2, 3, 8, 0, 0, 0],
    [0, 0, 0, 7, 4, 0, 8, 0, 9],
    [0, 6, 8, 1, 0, 9, 0, 0, 2],
    [0, 3, 5, 4, 0, 0, 0, 0, 8],
    [6, 0, 7, 8, 0, 2, 5, 0, 1],
    [8, 0, 0, 0, 0, 5, 7, 6, 0],
    [2, 0, 0, 6, 0, 3, 1, 9, 0],
    [7, 0, 9, 0, 2, 1, 0, 0, 0],
    [0, 0, 0, 9, 7, 4, 0, 8, 0]];

/********* printBoard and loadNewPuzzle 
 * are the only functions you need to implement. 
 ********************/


/*printBoard - The values of the sudoku puzzle above should be 
  displayed in the table in index.html
  Modify the DOM using JavaScript. Notice each <td> has an id. 
  The value at sol[0][0] should go in <td id="r11">. 
  The value at sol[0][1] should go in <td id="r12"> and so on...
  Loop through the two-dimensional array sol above and place each value 
  in a <td> element.
  */
   
var printBoard = function() {
    // Loop through each row of the 2D array 'sol'
    for (var i = 0; i < 9; i++) {
        // Loop through each column of the 2D array 'sol'
        for (var j = 0; j < 9; j++) {
            // Construct the ID for the <td> element (e.g., "r11", "r12"...)
            // i+1 and j+1 are used because array indices are 0-8 but IDs are 1-9
            var cellId = "r" + (i + 1) + (j + 1);
            
            // Get the element by its ID
            var cell = document.getElementById(cellId);
            
            // Set the cell text to the number in the array. 
            // Per instructions, use 0 if the cell is empty
            cell.textContent = sol[i][j];
        }
    }
};

/*
    loadNewPuzzle - 
    Make a call to the Sudoku API: 
    https://sudoku-api.vercel.app/api/dosuku

    Examine the JSON. A new 9x9 puzzle is returned nested in the 
    JSON. Drill down to it and assign it to the array sol.

*/
var loadNewPuzzle = function() {
    var request = new XMLHttpRequest();
    
    // Open a connection to the Sudoku API
    request.open("GET", "https://sudoku-api.vercel.app/api/dosuku");

    request.onload = function() {
        // Parse the incoming JSON string into a JavaScript object and log it to console for debugging
        var data = JSON.parse(this.response);
        console.log(data);
        // Drill down into the JSON to get the 9x9 grid ("newboard", "grids", "value" are all from the API)
        sol = data.newboard.grids[0].value;
        // After updating the 'sol' array, refresh the board on the screen
        printBoard();
    };

    // Send the request to the server
    request.send();
};


//Check if value is in the row
var isInRow = function(row, number) {    
    for (var col = 0; col < 9; col++) {
        if (sol[row][col] == number) {
            return true;
        }
    }
    return false;
};

//Check if value is in the column
var isInCol = function(col, number) {    
    for (var row = 0; row < 9; row++) {
        if (sol[row][col] == number) {
            return true;
        }
    }     
    return false;
};

// Check if value is in its 3x3 box
var isInBox = function(row, col, number) {
    r = row - row % 3;
    c = col - col % 3;

    for (i = r; i < r + 3; i++) {
        for (j = c; j < c + 3; j++) {            
            if (sol[i][j] == number) {
                return true;
            }
        }
    }
    return false;
};

var isOk = function(row, col, number) {
    return !isInRow(row,number) && !isInCol(col,number) && !isInBox(row, col, number);
}

var solve = function () {
    for (var row = 0; row < 9; row++) {
        for (var col = 0; col < 9; col++) {
         // we search an empty cell
            if (sol[row][col] == 0) {
           // we try possible numbers
                for (var number = 1; number <= 9; number++) {
                    if (isOk(row, col, number)) {
                    // number ok. it respects sudoku constraints
                        sol[row][col] = number;
                        if (solve()) { // we continue to the next empty cell
                            return true;
                        } else { // if not a solution, we empty the cell and we continue
                            sol[row][col] = 0;
                        }
                    }
                }
                return false; //backtrack and try the next possible number
            }
        }
    }
    printBoard();
    return true;
};
// function will get called when page loads
document.addEventListener('DOMContentLoaded', function() {
    printBoard();
});