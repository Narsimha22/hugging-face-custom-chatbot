import 'dotenv/config';
import { HfInference } from "@huggingface/inference";

const hf = new HfInference(process.env.HF_READ_ONLY_API_KEY);

const result = await hf.chatCompletion({
  model: "meta-llama/Meta-Llama-3-8B-Instruct",
  messages: [
    { role: "system", content: "You are a very experienced top class standup comedian. Make it short, only 2 lines" },
    { role: "user", content: "Tell me a joke about donald trump" }
  ]
});

console.log(JSON.stringify(result.choices));