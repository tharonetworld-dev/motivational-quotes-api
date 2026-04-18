from fastapi import FastAPI, HTTPException, Query
import random

app = FastAPI(
    title="Motivational Quotes API",
    description="Get motivational quotes by category. Perfect for apps, dashboards, and daily inspiration.",
    version="1.0.0"
)

QUOTES = {
    "founders": [
        {"quote": "Stay hungry, stay foolish.", "author": "Steve Jobs"},
        {"quote": "The best way to predict the future is to create it.", "author": "Peter Drucker"},
        {"quote": "Move fast and break things.", "author": "Mark Zuckerberg"},
        {"quote": "If you are not embarrassed by the first version of your product, you've launched too late.", "author": "Reid Hoffman"},
        {"quote": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
        {"quote": "Don't worry about failure. Worry about the chances you miss when you don't even try.", "author": "Jack Canfield"},
        {"quote": "Ideas are easy. Implementation is hard.", "author": "Guy Kawasaki"},
        {"quote": "Your most unhappy customers are your greatest source of learning.", "author": "Bill Gates"},
        {"quote": "Chase the vision, not the money.", "author": "Tony Hsieh"},
        {"quote": "The secret to successful hiring is this: look for the people who want to change the world.", "author": "Marc Benioff"},
    ],
    "fitness": [
        {"quote": "No pain, no gain.", "author": "Unknown"},
        {"quote": "The body achieves what the mind believes.", "author": "Unknown"},
        {"quote": "Take care of your body. It's the only place you have to live.", "author": "Jim Rohn"},
        {"quote": "Fitness is not about being better than someone else. It's about being better than you used to be.", "author": "Unknown"},
        {"quote": "The only bad workout is the one that didn't happen.", "author": "Unknown"},
        {"quote": "Success usually comes to those who are too busy to be looking for it.", "author": "Henry David Thoreau"},
        {"quote": "All progress takes place outside the comfort zone.", "author": "Michael John Bobak"},
        {"quote": "If it doesn't challenge you, it doesn't change you.", "author": "Fred DeVito"},
        {"quote": "You don't have to be great to start, but you have to start to be great.", "author": "Zig Ziglar"},
        {"quote": "Strength does not come from the body. It comes from the will.", "author": "Unknown"},
    ],
    "stoicism": [
        {"quote": "You have power over your mind, not outside events. Realize this, and you will find strength.", "author": "Marcus Aurelius"},
        {"quote": "The impediment to action advances action. What stands in the way becomes the way.", "author": "Marcus Aurelius"},
        {"quote": "It is not the man who has too little that is poor, but the man who hankers after more.", "author": "Seneca"},
        {"quote": "Waste no more time arguing about what a good man should be. Be one.", "author": "Marcus Aurelius"},
        {"quote": "He who fears death will never do anything worthy of a man who is alive.", "author": "Seneca"},
        {"quote": "Do not indulge in dreams of what you have not, but count the blessings you actually possess.", "author": "Marcus Aurelius"},
        {"quote": "Man is not worried by real problems so much as by imagined anxieties about real problems.", "author": "Epictetus"},
        {"quote": "First say to yourself what you would be; and then do what you have to do.", "author": "Epictetus"},
        {"quote": "No man is free who is not master of himself.", "author": "Epictetus"},
        {"quote": "Luck is what happens when preparation meets opportunity.", "author": "Seneca"},
    ],
    "money": [
        {"quote": "The more you learn, the more you earn.", "author": "Warren Buffett"},
        {"quote": "Don't work for money. Make money work for you.", "author": "Robert Kiyosaki"},
        {"quote": "Wealth is not about having a lot of money. It's about having a lot of options.", "author": "Chris Rock"},
        {"quote": "An investment in knowledge pays the best interest.", "author": "Benjamin Franklin"},
        {"quote": "The habit of saving is itself an education.", "author": "T.T. Munger"},
        {"quote": "It's not about how much money you make, but how much money you keep.", "author": "Robert Kiyosaki"},
        {"quote": "Formal education will make you a living. Self-education will make you a fortune.", "author": "Jim Rohn"},
        {"quote": "Money is a terrible master but an excellent servant.", "author": "P.T. Barnum"},
        {"quote": "Never spend your money before you have earned it.", "author": "Thomas Jefferson"},
        {"quote": "Rich people have small TVs and big libraries.", "author": "Zig Ziglar"},
    ],
    "discipline": [
        {"quote": "Discipline is the bridge between goals and accomplishment.", "author": "Jim Rohn"},
        {"quote": "We must all suffer one of two things: the pain of discipline or the pain of regret.", "author": "Jim Rohn"},
        {"quote": "Self-discipline is the magic power that makes you virtually unstoppable.", "author": "Dan Kennedy"},
        {"quote": "Success is nothing more than a few simple disciplines practiced every day.", "author": "Jim Rohn"},
        {"quote": "The most important thing is to be able to do what you want when you want.", "author": "Unknown"},
        {"quote": "With self-discipline, almost anything is possible.", "author": "Theodore Roosevelt"},
        {"quote": "Motivation gets you started. Habit keeps you going.", "author": "Jim Ryun"},
        {"quote": "Small disciplines repeated with consistency every day lead to great achievements gained slowly over time.", "author": "John C. Maxwell"},
        {"quote": "Do the hard jobs first. The easy jobs will take care of themselves.", "author": "Dale Carnegie"},
        {"quote": "Discipline yourself to do the things you need to do when you need to do them.", "author": "Lee Iacocca"},
    ],
    "life": [
        {"quote": "In the end, it's not the years in your life that count. It's the life in your years.", "author": "Abraham Lincoln"},
        {"quote": "Life is what happens when you're busy making other plans.", "author": "John Lennon"},
        {"quote": "The purpose of life is not to be happy. It is to be useful.", "author": "Ralph Waldo Emerson"},
        {"quote": "You only live once, but if you do it right, once is enough.", "author": "Mae West"},
        {"quote": "In three words I can sum up everything I've learned about life: it goes on.", "author": "Robert Frost"},
        {"quote": "Life is not measured by the number of breaths we take, but by the moments that take our breath away.", "author": "Maya Angelou"},
        {"quote": "If you want to live a happy life, tie it to a goal, not to people or things.", "author": "Albert Einstein"},
        {"quote": "Never let the fear of striking out keep you from playing the game.", "author": "Babe Ruth"},
        {"quote": "The most common form of despair is not being who you are.", "author": "Søren Kierkegaard"},
        {"quote": "You miss 100% of the shots you don't take.", "author": "Wayne Gretzky"},
    ],
    "success": [
        {"quote": "Success is not final; failure is not fatal. It is the courage to continue that counts.", "author": "Winston Churchill"},
        {"quote": "The road to success and the road to failure are almost exactly the same.", "author": "Colin R. Davis"},
        {"quote": "Success usually comes to those who are too busy to be looking for it.", "author": "Henry David Thoreau"},
        {"quote": "Opportunities don't happen. You create them.", "author": "Chris Grosser"},
        {"quote": "Don't be afraid to give up the good to go for the great.", "author": "John D. Rockefeller"},
        {"quote": "I find that the harder I work, the more luck I seem to have.", "author": "Thomas Jefferson"},
        {"quote": "The secret of success is to do the common thing uncommonly well.", "author": "John D. Rockefeller"},
        {"quote": "I never dreamed about success. I worked for it.", "author": "Estee Lauder"},
        {"quote": "Success is walking from failure to failure with no loss of enthusiasm.", "author": "Winston Churchill"},
        {"quote": "If you really look closely, most overnight successes took a long time.", "author": "Steve Jobs"},
    ],
}

ALL_CATEGORIES = list(QUOTES.keys())


@app.get("/random")
async def get_random_quote(
    category: str = Query(None, description=f"Quote category. Options: {', '.join(ALL_CATEGORIES)}")
):
    """Get a random motivational quote, optionally filtered by category."""
    if category:
        category = category.lower()
        if category not in QUOTES:
            raise HTTPException(
                status_code=400,
                detail=f"Unknown category '{category}'. Available: {', '.join(ALL_CATEGORIES)}"
            )
        quote = random.choice(QUOTES[category])
    else:
        all_quotes = [q for quotes in QUOTES.values() for q in quotes]
        quote = random.choice(all_quotes)

    return {
        "quote": quote["quote"],
        "author": quote["author"],
        "category": category or "mixed"
    }


@app.get("/categories")
async def list_categories():
    """List all available quote categories."""
    return {
        "count": len(ALL_CATEGORIES),
        "categories": ALL_CATEGORIES
    }


@app.get("/quotes")
async def get_quotes(
    category: str = Query(..., description=f"Quote category. Options: {', '.join(ALL_CATEGORIES)}"),
    limit: int = Query(5, description="Number of quotes to return (max 10)", le=10)
):
    """Get multiple quotes from a specific category."""
    category = category.lower()
    if category not in QUOTES:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown category '{category}'. Available: {', '.join(ALL_CATEGORIES)}"
        )

    quotes = random.sample(QUOTES[category], min(limit, len(QUOTES[category])))

    return {
        "category": category,
        "count": len(quotes),
        "quotes": quotes
    }