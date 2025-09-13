from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List, Optional
import sys
import os

# Add the lib directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lib'))

try:
    from granite_model import get_granite_model
except ImportError as e:
    print(f"Warning: Could not import granite_model: {e}")
    get_granite_model = None

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    persona: str = "student"

class BudgetRequest(BaseModel):
    income: float
    expenses: Dict[str, float]
    savings_goal: float
    persona: str = "student"

class SpendingInsightsRequest(BaseModel):
    monthly_expenses: Dict[str, float]
    income: float
    goals: List[Dict[str, any]] = []
    persona: str = "student"
    time_period: str = "monthly"

class SpendingForecastRequest(BaseModel):
    monthly_spending: List[Dict[str, float]]
    categories: List[str]
    persona: str = "student"

class NLURequest(BaseModel):
    text: str

class ChatResponse(BaseModel):
    response: str
    persona: str
    success: bool

class EnhancedChatResponse(BaseModel):
    response: str
    persona: str
    success: bool
    nlu_analysis: Optional[Dict] = None
    context_used: Optional[Dict] = None

class NLUResponse(BaseModel):
    sentiment: str
    sentiment_score: float
    keywords: List[str]
    entities: List[Dict[str, any]]
    concepts: List[str]
    emotions: Dict[str, float]
    success: bool

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """Handle general financial questions"""
    try:
        if get_granite_model is None:
            return ChatResponse(
                response="Financial AI is currently unavailable. Please try again later.",
                persona=request.persona,
                success=False
            )
        
        if not request.message or len(request.message.strip()) < 3:
            return ChatResponse(
                response="Please provide a more detailed financial question so I can give you better advice.",
                persona=request.persona,
                success=False
            )
        
        model = get_granite_model()
        
        try:
            response = model.generate_financial_advice(request.message.strip(), request.persona)
            
            # Validate response quality
            if not response or len(response.strip()) < 20:
                response = "I'd be happy to help with your financial question. Could you please provide more specific details about your situation?"
            
        except Exception as model_error:
            print(f"Model generation error: {model_error}")
            response = "I'm having trouble processing your request right now. Please try rephrasing your question or try again in a moment."
        
        return ChatResponse(
            response=response,
            persona=request.persona,
            success=True
        )
    except Exception as e:
        print(f"Chat endpoint error: {e}")
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")

@router.post("/chat-enhanced", response_model=EnhancedChatResponse)
async def enhanced_chat_endpoint(request: ChatRequest):
    """Handle financial questions with NLU context analysis"""
    try:
        if get_granite_model is None:
            return EnhancedChatResponse(
                response="Financial AI is currently unavailable. Please try again later.",
                persona=request.persona,
                success=False
            )
        
        model = get_granite_model()
        result = model.generate_contextual_advice(request.message, request.persona)
        
        return EnhancedChatResponse(
            response=result["response"],
            persona=request.persona,
            success=True,
            nlu_analysis=result.get("nlu_analysis"),
            context_used=result.get("context_used")
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating enhanced response: {str(e)}")

@router.post("/nlu-analysis", response_model=NLUResponse)
async def nlu_analysis_endpoint(request: NLURequest):
    """Perform NLU analysis on text"""
    try:
        if get_granite_model is None:
            raise HTTPException(status_code=503, detail="NLU service is currently unavailable")
        
        model = get_granite_model()
        result = model.analyze_text_nlu(request.text)
        
        if result.get("success", False):
            return NLUResponse(
                sentiment=result["sentiment"],
                sentiment_score=result["sentiment_score"],
                keywords=result["keywords"],
                entities=result["entities"],
                concepts=result["concepts"],
                emotions=result["emotions"],
                success=True
            )
        else:
            raise HTTPException(status_code=500, detail=f"NLU analysis failed: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error performing NLU analysis: {str(e)}")

@router.post("/budget-analysis", response_model=ChatResponse)
async def budget_analysis_endpoint(request: BudgetRequest):
    """Analyze budget data and provide insights"""
    try:
        if get_granite_model is None:
            return ChatResponse(
                response="Budget analysis is currently unavailable. Please try again later.",
                persona=request.persona,
                success=False
            )
        
        if request.income <= 0:
            return ChatResponse(
                response="Please provide a valid income amount greater than $0 for budget analysis.",
                persona=request.persona,
                success=False
            )
        
        if not request.expenses or sum(request.expenses.values()) <= 0:
            return ChatResponse(
                response="Please provide valid expense categories and amounts for budget analysis.",
                persona=request.persona,
                success=False
            )
        
        if request.savings_goal < 0:
            return ChatResponse(
                response="Please provide a valid savings goal (0 or greater) for budget analysis.",
                persona=request.persona,
                success=False
            )
        
        model = get_granite_model()
        budget_data = {
            'income': request.income,
            'expenses': request.expenses,
            'savings_goal': request.savings_goal,
            'persona': request.persona
        }
        
        try:
            response = model.analyze_budget(budget_data)
            
            # Validate response quality
            if not response or len(response.strip()) < 50:
                response = f"Based on your budget with ${request.income:,.2f} income and ${sum(request.expenses.values()):,.2f} in expenses, you have ${request.income - sum(request.expenses.values()):,.2f} remaining. I recommend reviewing your top spending categories and finding ways to optimize your budget to reach your ${request.savings_goal:,.2f} savings goal."
                
        except Exception as model_error:
            print(f"Budget analysis error: {model_error}")
            total_expenses = sum(request.expenses.values())
            remaining = request.income - total_expenses
            response = f"I can see you have ${request.income:,.2f} in monthly income with ${total_expenses:,.2f} in expenses, leaving ${remaining:,.2f}. Your top expense categories are: {', '.join(sorted(request.expenses.keys(), key=lambda x: request.expenses[x], reverse=True)[:3])}. Consider reviewing these areas for potential savings to reach your ${request.savings_goal:,.2f} goal."
        
        return ChatResponse(
            response=response,
            persona=request.persona,
            success=True
        )
    except Exception as e:
        print(f"Budget analysis endpoint error: {e}")
        raise HTTPException(status_code=500, detail=f"Error analyzing budget: {str(e)}")

@router.post("/spending-insights", response_model=ChatResponse)
async def spending_insights_endpoint(request: SpendingInsightsRequest):
    """Generate detailed spending insights and behavioral analysis"""
    try:
        if get_granite_model is None:
            return ChatResponse(
                response="Spending insights analysis is currently unavailable. Please try again later.",
                persona=request.persona,
                success=False
            )
        
        if request.income <= 0:
            return ChatResponse(
                response="Please provide a valid income amount for spending analysis.",
                persona=request.persona,
                success=False
            )
        
        if not request.monthly_expenses or sum(request.monthly_expenses.values()) <= 0:
            return ChatResponse(
                response="Please provide valid monthly expense data for spending analysis.",
                persona=request.persona,
                success=False
            )
        
        model = get_granite_model()
        spending_data = {
            'monthly_expenses': request.monthly_expenses,
            'income': request.income,
            'goals': request.goals,
            'persona': request.persona,
            'time_period': request.time_period
        }
        
        try:
            response = model.analyze_spending_insights(spending_data)
            
            # Validate and enhance response if needed
            if not response or len(response.strip()) < 100:
                total_expenses = sum(request.monthly_expenses.values())
                top_categories = sorted(request.monthly_expenses.items(), key=lambda x: x[1], reverse=True)[:3]
                savings_rate = ((request.income - total_expenses) / request.income * 100) if request.income > 0 else 0
                
                response = f"""SPENDING ANALYSIS SUMMARY:

Your current savings rate is {savings_rate:.1f}% with ${request.income - total_expenses:,.2f} remaining after expenses.

TOP SPENDING CATEGORIES:
1. {top_categories[0][0]}: ${top_categories[0][1]:,.2f} ({top_categories[0][1]/total_expenses*100:.1f}% of expenses)
2. {top_categories[1][0]}: ${top_categories[1][1]:,.2f} ({top_categories[1][1]/total_expenses*100:.1f}% of expenses)
3. {top_categories[2][0]}: ${top_categories[2][1]:,.2f} ({top_categories[2][1]/total_expenses*100:.1f}% of expenses)

RECOMMENDATIONS:
- Focus on optimizing your top spending categories
- Consider setting specific limits for discretionary spending
- Track your expenses weekly to identify patterns
- Look for subscription services or recurring charges you can reduce"""
                
        except Exception as model_error:
            print(f"Spending insights error: {model_error}")
            # Provide fallback analysis
            total_expenses = sum(request.monthly_expenses.values())
            top_category = max(request.monthly_expenses.items(), key=lambda x: x[1])
            savings_rate = ((request.income - total_expenses) / request.income * 100) if request.income > 0 else 0
            
            response = f"Your spending analysis shows a {savings_rate:.1f}% savings rate. Your largest expense category is {top_category[0]} at ${top_category[1]:,.2f} per month. Consider reviewing this category for optimization opportunities."
        
        return ChatResponse(
            response=response,
            persona=request.persona,
            success=True
        )
    except Exception as e:
        print(f"Spending insights endpoint error: {e}")
        raise HTTPException(status_code=500, detail=f"Error generating spending insights: {str(e)}")

@router.post("/spending-forecast", response_model=ChatResponse)
async def spending_forecast_endpoint(request: SpendingForecastRequest):
    """Generate spending forecasts and trend analysis"""
    try:
        if get_granite_model is None:
            return ChatResponse(
                response="Spending forecast is currently unavailable. Please try again later.",
                persona=request.persona,
                success=False
            )
        
        model = get_granite_model()
        historical_data = {
            'monthly_spending': request.monthly_spending,
            'categories': request.categories,
            'persona': request.persona
        }
        
        response = model.generate_spending_forecast(historical_data)
        
        return ChatResponse(
            response=response,
            persona=request.persona,
            success=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating spending forecast: {str(e)}")

@router.get("/health")
async def health_check():
    """Check if the AI model is loaded and ready"""
    try:
        if get_granite_model is None:
            return {"status": "error", "message": "Model not available"}
        
        model = get_granite_model()
        return {
            "status": "healthy", 
            "model_loaded": model.model is not None,
            "device": model.device,
            "nlu_available": model.nlu_analyzer is not None
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
