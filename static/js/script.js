// =========================================
// Elements
// =========================================

const predictBtn = document.getElementById("predictBtn");
const newsText = document.getElementById("newsText");

const loading = document.getElementById("loading");
const resultSection = document.getElementById("resultSection");

const prediction = document.getElementById("prediction");
const confidence = document.getElementById("confidence");
const confidenceBar = document.getElementById("confidenceBar");

const risk = document.getElementById("risk");
const language = document.getElementById("language");
const category = document.getElementById("category");

const keywords = document.getElementById("keywords");
const explanation = document.getElementById("explanation");
const recommendations = document.getElementById("recommendations");
const factLinks = document.getElementById("factLinks");

const copyBtn = document.getElementById("copyBtn");

// =========================================
// Analyze News
// =========================================

predictBtn.addEventListener("click", async () => {

    const article = newsText.value.trim();

    if(article.length===0){

        alert("Please enter a news article.");

        return;

    }

    loading.style.display="block";

    resultSection.style.display="none";

    try{

        const response=await fetch("/predict",{

            method:"POST",

            headers:{

                "Content-Type":"application/json"

            },

            body:JSON.stringify({

                text:article

            })

        });

        const data=await response.json();

        loading.style.display="none";

        if(!response.ok){

            alert(data.message);

            return;

        }

        showResult(data);

    }

    catch(error){

        loading.style.display="none";

        alert("Server Error");

        console.error(error);

    }

});
// =========================================
// Show Result
// =========================================

function showResult(data){

    resultSection.style.display = "block";

    resultSection.classList.add("fade-up");

    // -----------------------------
    // Prediction
    // -----------------------------

    prediction.innerText = data.prediction;

    if(data.prediction.toLowerCase() === "real"){

        prediction.classList.remove("fake");
        prediction.classList.add("real");

        confidenceBar.classList.remove("bg-danger");
        confidenceBar.classList.add("bg-success");

    }

    else{

        prediction.classList.remove("real");
        prediction.classList.add("fake");

        confidenceBar.classList.remove("bg-success");
        confidenceBar.classList.add("bg-danger");

    }

    // -----------------------------
    // Confidence
    // -----------------------------

    confidence.innerText = data.confidence + "%";

    confidenceBar.style.width = data.confidence + "%";

    confidenceBar.innerText = data.confidence + "%";

    // -----------------------------
    // Other Information
    // -----------------------------

    risk.innerText = data.risk;

    language.innerText = data.language;

    category.innerText = data.category;

    // -----------------------------
    // Keywords
    // -----------------------------

    keywords.innerHTML = "";

    if(data.keywords && data.keywords.length > 0){

        data.keywords.forEach(word=>{

            keywords.innerHTML +=
            `<span class="keyword">${word}</span>`;

        });

    }

    else{

        keywords.innerHTML =
        "<p>No important keywords found.</p>";

    }

    // -----------------------------
    // Explanation
    // -----------------------------

    explanation.innerHTML = "";

    if(data.explanation){

        data.explanation.forEach(item=>{

            explanation.innerHTML +=
            `<li class="list-group-item">${item}</li>`;

        });

    }

    // -----------------------------
    // Recommendations
    // -----------------------------

    recommendations.innerHTML = "";

    if(data.recommendations){

        data.recommendations.forEach(item=>{

            recommendations.innerHTML +=
            `<li class="list-group-item">${item}</li>`;

        });

    }

    // -----------------------------
    // Fact Check Links
    // -----------------------------

    factLinks.innerHTML = "";

    if(data.fact_check){

        data.fact_check.forEach(site=>{

            factLinks.innerHTML +=

            `
            <div class="col-md-3">

                <div class="fact-card">

                    <i class="fa-solid fa-shield-check"></i>

                    <h5>${site.name}</h5>

                    <a href="${site.url}"

                       target="_blank">

                        Visit Website

                    </a>

                </div>

            </div>
            `;

        });

    }

    // Scroll to result

    resultSection.scrollIntoView({

        behavior:"smooth"

    });

}
// =========================================
// Copy Result
// =========================================

copyBtn.addEventListener("click", () => {

    const resultText = `
Prediction : ${prediction.innerText}

Confidence : ${confidence.innerText}

Risk : ${risk.innerText}

Language : ${language.innerText}

Category : ${category.innerText}
`;

    navigator.clipboard.writeText(resultText);

    showToast("Result copied to clipboard!");

});


// =========================================
// Toast Notification
// =========================================

function showToast(message){

    document.getElementById("toastMessage").innerText = message;

    const toastElement = document.getElementById("liveToast");

    const toast = new bootstrap.Toast(toastElement);

    toast.show();

}


// =========================================
// Ctrl + Enter Shortcut
// =========================================

newsText.addEventListener("keydown", function(e){

    if(e.ctrlKey && e.key==="Enter"){

        predictBtn.click();

    }

});


// =========================================
// Auto Resize Textarea
// =========================================

newsText.addEventListener("input", function(){

    this.style.height="auto";

    this.style.height=this.scrollHeight+"px";

});


// =========================================
// Optional Dark Mode
// =========================================

// Add a button with id="darkModeBtn" in HTML
// if you want to enable this feature.

const darkBtn=document.getElementById("darkModeBtn");

if(darkBtn){

    darkBtn.addEventListener("click",()=>{

        document.body.classList.toggle("dark");

        if(document.body.classList.contains("dark")){

            localStorage.setItem("theme","dark");

        }

        else{

            localStorage.setItem("theme","light");

        }

    });

    window.addEventListener("load",()=>{

        const theme=localStorage.getItem("theme");

        if(theme==="dark"){

            document.body.classList.add("dark");

        }

    });

}


// =========================================
// Smooth Fade Animation
// =========================================

window.addEventListener("load",()=>{

    document.querySelectorAll(".card").forEach(card=>{

        card.classList.add("fade-up");

    });

});


// =========================================
// Footer Year (Optional)
// =========================================

const year=document.getElementById("year");

if(year){

    year.innerText=new Date().getFullYear();

}


// =========================================
// Console
// =========================================

console.log("Fake News Detection AI Loaded Successfully");