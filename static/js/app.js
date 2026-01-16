let userId = null;

function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
	credentials: "include",
        body: JSON.stringify({ username, password })
    })
    .then(r => r.json())
    .then(d => {
	console.log(d);
        if(d.success){
            window.location.href = "/kits/" + d.user_id;
        } else {
	    document.getElementById("login-error").textContent = d.message;
        }
    })
    .catch(err => {
        console.error(err);
        alert("Ошибка сети");
    });
}
