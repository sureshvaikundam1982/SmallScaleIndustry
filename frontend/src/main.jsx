const login = async () => {
  console.log("Login button clicked");

  try {
    const response = await fetch("http://127.0.0.1:8000/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        email,
        password,
      }),
    });

    console.log("Status:", response.status);

    const data = await response.json();

    console.log("Response:", data);

    alert("Welcome " + data.user);
  } catch (error) {
    console.error("Login Error:", error);
    alert("Error: " + error.message);
  }
};
