function updateClock() {

    const now = new Date();

    const date = now.toLocaleDateString();

    const time = now.toLocaleTimeString();

    const dateElement = document.getElementById("currentDate");
    const timeElement = document.getElementById("currentTime");

    if (dateElement) {
        dateElement.innerText = date;
    }

    if (timeElement) {
        timeElement.innerText = time;
    }

}

updateClock();

setInterval(updateClock,1000);
const socketProtocol = window.location.protocol === "https:" ? "wss" : "ws";
const socket = new WebSocket(`${socketProtocol}://${window.location.host}/ws/dashboard`);

socket.onopen = () => {

    console.log("Dashboard Connected");

    socket.send("connected");

};

socket.onmessage = (event) => {

    const data = JSON.parse(event.data);

    if(data.type==="new_event"){

        alert(data.message);

    }

};
