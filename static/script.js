function startVoice() {

    var recognition = new webkitSpeechRecognition();

    recognition.lang = "en-US";

    recognition.start();

    recognition.onresult = function(event) {

        var speech = event.results[0][0].transcript.toLowerCase();

        speech = speech.replace(/next/g, ",");

        var words = speech.split(",");

        if(words.length >= 4){

            document.getElementsByName("plant")[0].value = words[0].trim();
            document.getElementsByName("moisture")[0].value = words[1].trim();
            document.getElementsByName("nutrients")[0].value = words[2].trim();
            document.getElementsByName("salt")[0].value = words[3].trim();
        }
    };
}