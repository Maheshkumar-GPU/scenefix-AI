import { useState } from "react";
import API from "../api";

function PromptInput({
  setMessages,
  setImageUrl,
  messages
}) {

  const [prompt, setPrompt] = useState("");

  const generateImage = async () => {

    if (!prompt) return;

    // Add user message
    setMessages([
      ...messages,
      {
        role: "user",
        text: prompt
      }
    ]);

    try {

      const response = await API.post("/generate", {
        prompt: prompt
      });

      // Update image
      setImageUrl(response.data.image_url);

      // Add AI response
      setMessages(prev => [
        ...prev,
        {
          role: "ai",
          text: "Image generated successfully"
        }
      ]);

    } catch (error) {

      console.log(error);

    }

    setPrompt("");
  };

  return (

    <div className="prompt-box">

      <input
        type="text"
        placeholder="Type your prompt..."
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
      />

      <button onClick={generateImage}>
        Send
      </button>

    </div>
  );
}

export default PromptInput;