import { useState } from "react";

import "./App.css";

import ChatBox from "./components/ChatBox";
import PromptInput from "./components/PromptInput";
import ImageViewer from "./components/ImageViewer";

function App() {

  const [messages, setMessages] = useState([]);

  const [imageUrl, setImageUrl] = useState("");

  return (

    <div className="app">

      <div className="left-panel">

        <h1>SceneFix-AI</h1>

        <ChatBox messages={messages} />

        <PromptInput
          setMessages={setMessages}
          setImageUrl={setImageUrl}
          messages={messages}
        />

      </div>

      <div className="right-panel">

        <ImageViewer imageUrl={imageUrl} />

      </div>

    </div>
  );
}

export default App;