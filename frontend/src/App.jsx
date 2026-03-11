import { useState } from "react"
import axios from "axios"

function App() {

  const [file, setFile] = useState(null)
  const [email, setEmail] = useState("")
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState("")

  const handleSubmit = async () => {

    if (!file || !email) {
      setMessage("Please upload a file and enter email")
      return
    }

    const formData = new FormData()

    formData.append("file", file)
    formData.append("email", email)

    try {

      setLoading(true)

      const response = await axios.post(
        "https://sales-automator.onrender.com/analyze",
        formData
      )

      setMessage("Summary generated and sent to email!")

    } catch (error) {

      setMessage("Something went wrong")

    }

    setLoading(false)
  }

  return (

    <div style={{padding:40}}>

      <h1>Sales Insight Automator</h1>

      <input
        type="file"
        onChange={(e)=>setFile(e.target.files[0])}
      />

      <br /><br />

      <input
        placeholder="Enter recipient email"
        value={email}
        onChange={(e)=>setEmail(e.target.value)}
      />

      <br /><br />

      <button onClick={handleSubmit}>
        {loading ? "Analyzing..." : "Generate Insight"}
      </button>

      <p>{message}</p>

    </div>
  )
}

export default App