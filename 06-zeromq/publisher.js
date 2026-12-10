const zeromq = require("zeromq");

const socket = new zeromq.Publisher();
const channelName = process.argv[2] || "elifyarentalaz";

runPublisher();

async function runPublisher() {
    await socket.bind("tcp://127.0.0.1:9001");
    console.log("## Publisher hazır, " + channelName + " kanalına yayın yapılıyor...");

    let i = 0;
    setInterval(async () => {
        const message = "Mesaj #" + i++;
        await socket.send([channelName, message]);
        console.log("Gönderildi => " + message);
    }, 1000);
}
