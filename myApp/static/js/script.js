const display = (e) => { 
}
const child = document.body.hasChildNodes('div.row.my-5.view-table');
console.log(child);

if (child !== true){
    console.log("ChilNode Not Found!");
} else {
    const table = document.body.querySelector(".view-table");
    console.log(table);
    // document.body.style.display = "none"
}


// table.style.display = 'none';