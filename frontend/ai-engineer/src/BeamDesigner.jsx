import React, { useState } from "react";

export default function BeamDesigner() {
  const [result, setResult] = useState(null);

  // React 19 Async Action - this should be an async function that takes FormData
  async function calculateBeamParameters(formData) {
    // Get values directly from FormData
    const span_m = parseFloat(formData.get("span_m"));
    const udl_kNm = parseFloat(formData.get("udl_kNm"));

    // Make API call
    const response = await fetch("http://localhost:8000/api/beam-design", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        span_m: span_m,
        udl_kNm: udl_kNm
      })
    });

    if (!response.ok) {
      throw new Error("Failed to calculate beam parameters");
    }

    const data = await response.json();
    return data;
  }

  // Handler for the form action result
  async function handleSubmit(formData) {
    try {
      const result = await calculateBeamParameters(formData);
      setResult(result);
    } catch (error) {
      console.error("Calculation failed:", error);
      // Handle error state here
    }
  }

  return (
    <div style={{ padding: "20px" }}>
      <h2>Simply Supported Beam Designer</h2>

      {/* React 19 Form with action prop */}
      <form action={handleSubmit}>
        <label>
          Span (m):
          <input name="span_m" required />
        </label>
        <br /><br />

        <label>
          UDL (kN/m):
          <input name="udl_kNm" required />
        </label>
        <br /><br />

        <button type="submit">Calculate</button>
      </form>

      {result && (
        <div style={{ marginTop: "20px" }}>
          <h3>Results</h3>
          <p><strong>Max Moment:</strong> {result.max_bending_moment_kNm} kNm</p>
          <p><strong>Max Shear:</strong> {result.max_shear_force_kN} kN</p>
        </div>
      )}
    </div>
  );
}