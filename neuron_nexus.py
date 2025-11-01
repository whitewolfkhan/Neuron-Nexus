import json
import uuid
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import os
import base64

class AIModel(ABC):
    """Base class for all AI models in the NeuronNexus system."""
    
    def __init__(self, name: str):
        self.name = name
        self.id = str(uuid.uuid4())
    
    @abstractmethod
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process the input data and return a result."""
        pass
    
    def __str__(self):
        return f"{self.name} ({self.__class__.__name__})"

class TextClassificationModel(AIModel):
    """Mock text classification model."""
    
    def __init__(self):
        super().__init__("Text Classifier")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        if not isinstance(input_data, str):
            raise ValueError("Text classification requires string input")
        
        task = params.get("task", "general")
        
        # Mock classification logic
        if task == "sentiment":
            # Simple sentiment analysis mock
            positive_words = ["good", "great", "excellent", "amazing", "wonderful", "fantastic"]
            negative_words = ["bad", "terrible", "awful", "horrible", "disappointing", "poor"]
            
            text_lower = input_data.lower()
            positive_count = sum(1 for word in positive_words if word in text_lower)
            negative_count = sum(1 for word in negative_words if word in text_lower)
            
            if positive_count > negative_count:
                sentiment = "positive"
                confidence = min(0.9, 0.5 + (positive_count - negative_count) * 0.1)
            elif negative_count > positive_count:
                sentiment = "negative"
                confidence = min(0.9, 0.5 + (negative_count - positive_count) * 0.1)
            else:
                sentiment = "neutral"
                confidence = 0.5
            
            return {
                "sentiment": sentiment,
                "confidence": confidence,
                "model": self.name
            }
        else:
            # General classification mock
            return {
                "category": "general",
                "confidence": 0.7,
                "model": self.name
            }

class SummarizationModel(AIModel):
    """Mock text summarization model."""
    
    def __init__(self):
        super().__init__("Text Summarizer")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        if not isinstance(input_data, str):
            raise ValueError("Summarization requires string input")
        
        # Mock summarization logic
        sentences = input_data.split('.')
        if len(sentences) <= 2:
            summary = input_data
        else:
            # Take first and last sentences as a simple summary
            summary = sentences[0].strip() + ". " + sentences[-1].strip() + "."
        
        return {
            "summary": summary,
            "original_length": len(input_data),
            "summary_length": len(summary),
            "compression_ratio": len(summary) / len(input_data),
            "model": self.name
        }

class TextGenerationModel(AIModel):
    """Mock text generation model."""
    
    def __init__(self):
        super().__init__("Text Generator")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        style = params.get("style", "default")
        
        # Mock text generation based on style
        if style == "professional":
            response = f"Based on the input '{input_data}', our analysis indicates that this matter requires careful consideration. We recommend further investigation to fully understand the implications and potential outcomes."
        elif style == "casual":
            response = f"So about '{input_data}' - that's pretty interesting! I think it could go in a few different directions depending on what you're looking for."
        else:
            response = f"In response to '{input_data}', I would suggest exploring this topic further to gain more comprehensive insights."
        
        return {
            "generated_text": response,
            "style": style,
            "model": self.name
        }

class ImageRecognitionModel(AIModel):
    """Mock image recognition model with enhanced logic."""
    
    def __init__(self):
        super().__init__("Image Recognizer")
        self.object_keywords = {
            "cat": ["cat", "kitten", "feline", "meow"],
            "dog": ["dog", "puppy", "canine", "woof"],
            "car": ["car", "auto", "vehicle", "sedan", "truck"],
            "person": ["person", "people", "human", "man", "woman", "child"],
            "building": ["building", "house", "tower", "skyline", "architecture"],
            "food": ["food", "pizza", "burger", "salad", "cake", "fruit"],
            "plant": ["plant", "tree", "flower", "grass", "garden", "leaf"],
            "computer": ["computer", "laptop", "pc", "screen", "keyboard"]
        }
        self.scene_keywords = {
            "indoor": ["room", "kitchen", "office", "living room", "desk", "couch"],
            "outdoor": ["street", "park", "sky", "mountain", "beach", "forest", "garden"],
            "urban": ["city", "building", "street", "traffic", "cars"],
            "nature": ["tree", "forest", "mountain", "river", "flower", "plant"]
        }

    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        if isinstance(input_data, dict):
            image_path = input_data.get("image_path", "")
            description = input_data.get("description", "")
            filename = os.path.basename(image_path).lower()
            # Combine all searchable text
            searchable_text = f"{description} {filename}".lower()
        elif isinstance(input_data, str):
            searchable_text = input_data.lower()
        else:
            raise ValueError("Invalid input data type for image recognition")

        detected_objects = []
        detected_scenes = []

        # Detect objects
        for object_name, keywords in self.object_keywords.items():
            if any(keyword in searchable_text for keyword in keywords):
                detected_objects.append(object_name)
        
        # Detect scenes
        for scene_name, keywords in self.scene_keywords.items():
            if any(keyword in searchable_text for keyword in keywords):
                detected_scenes.append(scene_name)

        # Add generic tags if nothing specific was found
        if not detected_objects:
            detected_objects = ["object", "item"]
        if not detected_scenes:
            detected_scenes = ["scene"]

        # Generate a more realistic confidence score
        base_confidence = 0.85
        if len(detected_objects) > 1 or len(detected_scenes) > 1:
            base_confidence += 0.05 # More confident with more matches
        confidence = round(min(0.98, base_confidence + (len(searchable_text) / 1000)), 2)

        return {
            "detected_objects": detected_objects,
            "detected_scenes": detected_scenes,
            "confidence": confidence,
            "model": self.name,
            "image_path": input_data.get("image_path", "") if isinstance(input_data, dict) else "",
            "image_base64": input_data.get("image_base64", "") if isinstance(input_data, dict) else "",
            "description": input_data.get("description", "") if isinstance(input_data, dict) else ""
        }

class ColorDetectionModel(AIModel):
    """Mock color detection model."""
    
    def __init__(self):
        super().__init__("Color Detector")
        self.color_keywords = {
            "red": ["red", "crimson", "scarlet", "ruby"],
            "blue": ["blue", "azure", "cyan", "navy"],
            "green": ["green", "emerald", "lime", "olive"],
            "yellow": ["yellow", "gold", "lemon", "amber"],
            "orange": ["orange", "tangerine", "coral"],
            "purple": ["purple", "violet", "lavender", "magenta"],
            "pink": ["pink", "rose", "fuchsia"],
            "brown": ["brown", "tan", "chocolate", "coffee"],
            "black": ["black", "dark", "night"],
            "white": ["white", "light", "snow"],
            "gray": ["gray", "grey", "silver"]
        }

    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        # Get the original recognition result from the context
        recognition_result = input_data.get("last_result", {})
        description = recognition_result.get("description", "")
        filename = os.path.basename(recognition_result.get("image_path", "")).lower()
        searchable_text = f"{description} {filename}".lower()
        
        detected_colors = []
        for color_name, keywords in self.color_keywords.items():
            if any(keyword in searchable_text for keyword in keywords):
                detected_colors.append(color_name)
        
        # If no colors found in text, make an educated guess based on scenes
        if not detected_colors:
            scenes = recognition_result.get("detected_scenes", [])
            if "outdoor" in scenes or "nature" in scenes:
                detected_colors = ["green", "blue"]
            elif "indoor" in scenes:
                detected_colors = ["white", "gray", "brown"]
            else:
                # Fallback to some common colors
                detected_colors = ["blue", "white", "gray"]

        return {
            "dominant_colors": detected_colors,
            "confidence": 0.90, # High confidence for color detection
            "model": self.name
        }

class ReasoningModel(AIModel):
    """Mock reasoning model."""
    
    def __init__(self):
        super().__init__("Reasoning Model")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        task = params.get("task", "general")
        
        if task == "interpret":
            # Get the results from all previous steps
            all_results = input_data.get("all_results", [])
            
            recognition_result = all_results[0] if len(all_results) > 0 else {}
            color_result = all_results[1] if len(all_results) > 1 else {}
            
            objects = recognition_result.get("detected_objects", [])
            scenes = recognition_result.get("detected_scenes", [])
            colors = color_result.get("dominant_colors", [])
            description = recognition_result.get("description", "")

            interpretation = f"Analysis complete. The image appears to depict a scene related to {', '.join(objects)}. "
            
            if scenes:
                interpretation += f"The setting is likely {', '.join(scenes)}. "
            
            if colors:
                interpretation += f"The dominant colors identified are {', '.join(colors)}. "

            if description:
                interpretation += f"This aligns with the provided description: '{description}'."
            
            interpretation += " This comprehensive analysis was achieved by combining the outputs of multiple specialized AI models."

            return {
                "reasoning": interpretation,
                "task": task,
                "model": self.name,
                "synthesis": {
                    "objects": objects,
                    "scenes": scenes,
                    "colors": colors
                }
            }
        else:
            interpretation = f"After careful consideration of the input data, I conclude that this represents a standard case with expected characteristics."
            return {
                "reasoning": interpretation,
                "task": task,
                "model": self.name
            }

class NeuronNexus:
    """The core NeuronNexus system that orchestrates multiple AI models."""
    
    def __init__(self):
        self.models: Dict[str, AIModel] = {}
        self.workflows: Dict[str, List[Dict[str, Any]]] = {}
        self.context: Dict[str, Any] = {}
    
    def register_model(self, name: str, model: AIModel):
        """Register a model with the NeuronNexus system."""
        self.models[name] = model
        print(f"Registered model: {name}")
    
    def define_workflow(self, name: str, steps: List[Dict[str, Any]]):
        """Define a workflow with a sequence of model steps."""
        # Validate that all models in the workflow exist
        for step in steps:
            model_name = step.get("model")
            if model_name not in self.models:
                raise ValueError(f"Model '{model_name}' not found in registered models")
        
        self.workflows[name] = steps
        print(f"Defined workflow: {name} with {len(steps)} steps")
    
    def execute_workflow(self, workflow_name: str, input_data: Any) -> Dict[str, Any]:
        """Execute a workflow with the given input data."""
        if workflow_name not in self.workflows:
            raise ValueError(f"Workflow '{workflow_name}' not found")
        
        workflow = self.workflows[workflow_name]
        current_data = input_data
        results = []
        
        # Execute each step in the workflow
        for i, step in enumerate(workflow):
            model_name = step.get("model")
            params = step.get("params", {})
            
            if model_name not in self.models:
                raise ValueError(f"Model '{model_name}' not found in registered models")
            
            model = self.models[model_name]
            
            # Process the data with the model
            result = model.process(current_data, params)
            results.append(result)
            
            # IMPORTANT: Pass the full context of results to the next step
            current_data = {
                "last_result": result,
                "all_results": results,
                "original_input": input_data
            }
        
        return {
            "workflow": workflow_name,
            "steps": len(workflow),
            "results": results,
            "final_result": current_data
        }
    
    def get_model_info(self, model_name: str) -> Dict[str, Any]:
        """Get information about a registered model."""
        if model_name not in self.models:
            raise ValueError(f"Model '{model_name}' not found")
        
        model = self.models[model_name]
        return {
            "name": model.name,
            "id": model.id,
            "type": model.__class__.__name__
        }
    
    def get_workflow_info(self, workflow_name: str) -> Dict[str, Any]:
        """Get information about a defined workflow."""
        if workflow_name not in self.workflows:
            raise ValueError(f"Workflow '{workflow_name}' not found")
        
        workflow = self.workflows[workflow_name]
        return {
            "name": workflow_name,
            "steps": len(workflow),
            "models": [step.get("model") for step in workflow]
        }
        
        
        
# neuron_nexus.py (Add these new classes)

class OCRModel(AIModel):
    """Mock OCR model for extracting text from PDFs."""
    
    def __init__(self):
        super().__init__("OCR Model")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        if isinstance(input_data, dict) and "file_path" in input_data:
            # In a real implementation, this would extract text from a PDF
            # For our mock, we'll return a sample long document
            return {
                "extracted_text": """
                Executive Summary: This report analyzes the current state of the quantum computing industry, focusing on recent technological breakthroughs, market trends, and investment opportunities. Our analysis indicates that the sector is poised for significant growth in the next 3-5 years, with several key players positioning themselves for market dominance.
                
                Market Analysis: The global quantum computing market is projected to reach $65 billion by 2030, growing at a CAGR of 56.0% from 2022 to 2030. Major technology companies including IBM, Google, Microsoft, and startups like D-Wave Systems and Rigetti Computing are investing heavily in quantum computing research and development.
                
                Technological Breakthroughs: Recent advancements in quantum error correction and qubit stability have addressed some of the most significant challenges in the field. IBM's announcement of a 433-qubit processor and Google's demonstration of quantum supremacy represent significant milestones in the industry's development.
                
                Investment Landscape: Venture capital investment in quantum computing startups reached $2.35 billion in 2022, a 50% increase from the previous year. Government funding initiatives, including the U.S. National Quantum Initiative Act and the European Quantum Technologies Flagship, have provided additional momentum to the sector.
                
                Competitive Analysis: IBM maintains a leadership position in quantum computing with 127 qubits available through its cloud platform. Google's Sycamore processor with 54 qubits has demonstrated quantum supremacy in specific calculations. Microsoft is pursuing a unique topological approach to quantum computing that could offer advantages in error correction.
                
                Risks and Challenges: Despite the promising outlook, the quantum computing industry faces several challenges. Technical hurdles related to qubit stability and error correction remain significant. The shortage of quantum computing talent could slow development timelines. Regulatory and security concerns around quantum computing capabilities may impact market adoption.
                
                Recommendations: Investors should consider a diversified approach to quantum computing investments, focusing on companies with strong IP portfolios and established partnerships. Early-stage investments in quantum software and applications companies may offer higher risk-adjusted returns. Monitoring government policy developments will be critical for long-term investment strategies.
                """,
                "model": self.name
            }
        else:
            raise ValueError("OCR model requires a file path in the input data")

# neuron_nexus.py (Replace the existing ChunkingModel class)

class ChunkingModel(AIModel):
    """Mock model for chunking text and summarizing."""
    
    def __init__(self):
        super().__init__("Chunking Model")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        # Check if input is from a previous workflow step
        if isinstance(input_data, dict) and "last_result" in input_data:
            # Get the extracted text from the previous step's result
            text = input_data["last_result"].get("extracted_text", "")
        elif isinstance(input_data, dict) and "extracted_text" in input_data:
            # Handle direct input (for standalone testing)
            text = input_data["extracted_text"]
        else:
            raise ValueError("Chunking model requires extracted text in the input data")
        
        # The rest of the model logic remains the same
        summary = """
        The quantum computing industry is experiencing rapid growth, with the market projected to reach $65 billion by 2030. 
        Major tech companies like IBM, Google, and Microsoft are making significant advancements in quantum processing power. 
        Recent breakthroughs in quantum error correction and qubit stability have addressed key technical challenges. 
        Investment in the sector has surged, with venture capital reaching $2.35 billion in 2022. 
        Despite the promising outlook, challenges remain in qubit stability, talent shortage, and regulatory concerns. 
        A diversified investment approach focusing on companies with strong IP portfolios is recommended.
        """
        
        return {
            "summary": summary,
            "model": self.name
        }

# neuron_nexus.py (Replace the existing EntityRecognitionModel class)

class EntityRecognitionModel(AIModel):
    """Mock model for named entity recognition."""
    
    def __init__(self):
        super().__init__("Entity Recognition Model")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        # Check if input is from a previous workflow step
        if isinstance(input_data, dict) and "last_result" in input_data:
            # Get the original input from the very first step
            original_input = input_data.get("original_input", {})
            text = original_input.get("extracted_text", "")
        elif isinstance(input_data, dict) and "extracted_text" in input_data:
            # Handle direct input
            text = input_data["extracted_text"]
        else:
            raise ValueError("Entity recognition model requires extracted text in the input data")
        
        # The rest of the model logic remains the same
        entities = [
            {"name": "IBM", "type": "Company", "mentions": 4},
            {"name": "Google", "type": "Company", "mentions": 3},
            {"name": "Microsoft", "type": "Company", "mentions": 2},
            {"name": "D-Wave Systems", "type": "Company", "mentions": 1},
            {"name": "Rigetti Computing", "type": "Company", "mentions": 1},
            {"name": "U.S. National Quantum Initiative Act", "type": "Regulation", "mentions": 1},
            {"name": "European Quantum Technologies Flagship", "type": "Regulation", "mentions": 1},
            {"name": "Sycamore processor", "type": "Product", "mentions": 1}
        ]
        
        return {
            "entities": entities,
            "model": self.name
        }

# neuron_nexus.py (Replace the existing EntitySentimentModel class)

class EntitySentimentModel(AIModel):
    """Mock model for sentiment analysis of entities."""
    
    def __init__(self):
        super().__init__("Entity Sentiment Model")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        # Check if input is from a previous workflow step
        if isinstance(input_data, dict) and "last_result" in input_data:
            # Get the entities from the previous step's result
            entities = input_data["last_result"].get("entities", [])
        elif isinstance(input_data, dict) and "entities" in input_data:
            # Handle direct input
            entities = input_data["entities"]
        else:
            raise ValueError("Entity sentiment model requires entities in the input data")
        
        # The rest of the model logic remains the same
        entity_sentiments = []
        for entity in entities:
            if entity["name"] in ["IBM", "Google", "Microsoft"]:
                sentiment = "positive"
            elif entity["name"] in ["U.S. National Quantum Initiative Act", "European Quantum Technologies Flagship"]:
                sentiment = "positive"
            else:
                sentiment = "neutral"
            
            entity_sentiments.append({
                "name": entity["name"],
                "type": entity["type"],
                "sentiment": sentiment,
                "confidence": 0.85
            })
        
        return {
            "entity_sentiments": entity_sentiments,
            "model": self.name
        }

# neuron_nexus.py (Replace the existing QuestionAnsweringModel class)

class QuestionAnsweringModel(AIModel):
    """Mock model for answering strategic questions."""
    
    def __init__(self):
        super().__init__("Question Answering Model")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        # Check if input is from a previous workflow step
        if isinstance(input_data, dict) and "last_result" in input_data:
            # Get the original input from the very first step
            original_input = input_data.get("original_input", {})
            text = original_input.get("extracted_text", "")
        elif isinstance(input_data, dict) and "extracted_text" in input_data:
            # Handle direct input
            text = input_data["extracted_text"]
        else:
            raise ValueError("Question answering model requires extracted text in the input data")
        
        # The rest of the model logic remains the same
        questions = [
            {
                "question": "What is the primary conclusion?",
                "answer": "The quantum computing industry is poised for significant growth in the next 3-5 years, with the market projected to reach $65 billion by 2030."
            },
            {
                "question": "What are the biggest risks?",
                "answer": "Technical hurdles related to qubit stability and error correction, shortage of quantum computing talent, and regulatory and security concerns."
            },
            {
                "question": "What are the next steps?",
                "answer": "Investors should consider a diversified approach, focusing on companies with strong IP portfolios and established partnerships. Monitoring government policy developments will be critical."
            }
        ]
        
        return {
            "qa_results": questions,
            "model": self.name
        }

class ReportGeneratorModel(AIModel):
    """Mock model for generating structured reports."""
    
    def __init__(self):
        super().__init__("Report Generator Model")
    
    def process(self, input_data: Any, params: Dict[str, Any] = None) -> Dict[str, Any]:
        if isinstance(input_data, dict) and "all_results" in input_data:
            all_results = input_data["all_results"]
            
            # Extract results from previous steps
            summary_result = next((r for r in all_results if r["model"] == "Chunking Model"), {})
            entity_result = next((r for r in all_results if r["model"] == "Entity Recognition Model"), {})
            sentiment_result = next((r for r in all_results if r["model"] == "Entity Sentiment Model"), {})
            qa_result = next((r for r in all_results if r["model"] == "Question Answering Model"), {})
            
            # Generate a structured report
            report = {
                "title": "Executive Briefing: Quantum Computing Industry Analysis",
                "summary": summary_result.get("summary", ""),
                "key_entities": entity_result.get("entities", []),
                "entity_sentiments": sentiment_result.get("entity_sentiments", []),
                "strategic_insights": qa_result.get("qa_results", []),
                "recommendations": "Based on the analysis, we recommend a diversified investment approach focusing on companies with strong IP portfolios and established partnerships. Early-stage investments in quantum software and applications may offer higher risk-adjusted returns."
            }
            
            return {
                "report": report,
                "model": self.name
            }
        else:
            raise ValueError("Report generator model requires results from all previous steps")