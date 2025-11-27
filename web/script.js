document.getElementById("predictForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const data = {
        ph: parseFloat(document.getElementById("ph").value),
        hardness: parseFloat(document.getElementById("hardness").value),
        solids: parseFloat(document.getElementById("solids").value),
        chloramines: parseFloat(document.getElementById("chloramines").value),
        conductivity: parseFloat(document.getElementById("conductivity").value)
    };

    const res = await fetch("http://localhost:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
    });

    const result = await res.json();
    document.getElementById("result").innerText =
        `Water Quality: ${result.quality}`;
});
