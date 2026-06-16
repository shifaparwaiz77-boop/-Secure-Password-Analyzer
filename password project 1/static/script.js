function toggleVisibility() {
    const input = document.getElementById("passwordInput");
    const btn = document.getElementById("toggleBtn");
    if(input.type=="password")
    {
        input.type="text";
        btn.textContent = "hide";

    }
else{
    input.type="password";
    btn.textContent="see";
}
}
async function analyzePassword()
{
    const password = document.getElementById("passwordInput").value;
if(!password)
{
    alert("please enter a password first !");
    return;
}
const response = await fetch('/analyze',{
    method: 'Post',
    headers:{'content-type': 'application/json'},
    body: JSON.stringify({ password: password })    
});
const data = await response.json();
document.getElementById("result").classList.remove("hidden");
document.getElementById("scoreText").textContent = '${data.score} / 5 Stars';
const feedbacklist = document.getElementById("feedbacklist");
const feedbacklist = document.getElementById("feedbackSection");
feedbackList.innerHTML = "";
if (data.feedback.length >0){
    feedbackSection.style.display = "block";
    data.feedback.forEach(item=>{
        const li = document.createElement("li");
        li.textContent= item;
        feedbackList.appendChild(li);
    });
}
else{
    feedbackSection.style.display="none";
}
const breachText = document.getElementById("breachText");
if(data.breach_count >0)
{
breachText.innerHTML = '<strong>COMPROMISED!</strong>This password was exposed <strong>$(data.breach_count.toLocaleString()}</strong> times in data leakes.Do not use it!';
breachText.style.color = "#f43f5e";
}
else{
    breachText.innerHTML = "<strong> CLEAN!</strong> This password was not found in any public database leaks";
    breachText.style.color = "#4ade80";
}
}

