async function analyzeURL(){

let url=

document.getElementById(
"url"
).value

let response=

await fetch(

"/predict",

{

method:"POST",

headers:{

"Content-Type":

"application/json"

},

body:

JSON.stringify({

url:url

})

}

)

let data=

await response.json()

if(

data.result===

"INVALID URL"

){

alert(

"Invalid input.\nPlease enter a valid URL.\n\nExample:\nhttps://amazon.com"

)

return

}

if(

data.result===

"PHISHING DETECTED"

){

window.location=

"/danger?score="+

data.probability

}

else{

window.location=

"/safe?score="+

data.probability

}

}