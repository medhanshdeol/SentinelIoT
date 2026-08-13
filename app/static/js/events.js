const input = document.getElementById("searchInput");

if(input){

    input.addEventListener("keyup", function(){

        const filter = input.value.toLowerCase();

        const rows = document.querySelectorAll("#eventsTable tbody tr");

        rows.forEach(row=>{

            const text = row.innerText.toLowerCase();

            row.style.display = text.includes(filter)
                ? ""
                : "none";

        });

    });

}