import pygame
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
import random

# Define game and RL parameters
GRID_SIZE = 3
LEARNING_RATE = 0.001
DISCOUNT_FACTOR = 0.95
EPSILON = 1.0
EPSILON_DECAY = 0.995
MIN_EPSILON = 0.01
EPISODES = 10000
BATCH_SIZE = 32

# Initialize PyGame
pygame.init()
WIDTH, HEIGHT = 300, 300
LINE_WIDTH = 5
WIN_LINE_WIDTH = 10
SQUARE_SIZE = WIDTH // GRID_SIZE
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
SPACE = SQUARE_SIZE // 4
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)

# Initialize display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Tic-Tac-Toe AI')
screen.fill(BG_COLOR)

# Define the Q-network
class QNetwork(nn.Module):
    def __init__(self, input_size, output_size):
        super(QNetwork, self).__init__()
        self.fc1 = nn.Linear(input_size, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, output_size)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        return self.fc3(x)

model = QNetwork(GRID_SIZE**2, GRID_SIZE**2)
optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
criterion = nn.MSELoss()

# Helper functions for game mechanics
def draw_lines():
    for i in range(1, GRID_SIZE):
        pygame.draw.line(screen, LINE_COLOR, (0, i * SQUARE_SIZE), (WIDTH, i * SQUARE_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (i * SQUARE_SIZE, 0), (i * SQUARE_SIZE, HEIGHT), LINE_WIDTH)

def draw_figures(board):
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board[row, col] == 1:  # Player (circle)
                pygame.draw.circle(screen, CIRCLE_COLOR, (col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2), CIRCLE_RADIUS, CIRCLE_WIDTH)
            elif board[row, col] == -1:  # AI (cross)
                pygame.draw.line(screen, CROSS_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SPACE), CROSS_WIDTH)

def check_winner(board):
    for row in range(GRID_SIZE):
        if np.all(board[row, :] == 1): return 1
        if np.all(board[row, :] == -1): return -1
    for col in range(GRID_SIZE):
        if np.all(board[:, col] == 1): return 1
        if np.all(board[:, col] == -1): return -1
    if np.all(np.diag(board) == 1) or np.all(np.diag(np.fliplr(board)) == 1): return 1
    if np.all(np.diag(board) == -1) or np.all(np.diag(np.fliplr(board)) == -1): return -1
    if not np.any(board == 0): return 0  # Draw
    return None

def reset_board():
    return np.zeros((GRID_SIZE, GRID_SIZE))

# Reinforcement Learning Functions
def get_state(board):
    return board.flatten()

def choose_action(state, epsilon):
    if np.random.rand() < epsilon:
        return random.choice(np.where(state == 0)[0])
    with torch.no_grad():
        q_values = model(torch.tensor(state, dtype=torch.float32))
    return torch.argmax(q_values).item()

def train_step(memory, batch_size):
    if len(memory) < batch_size:
        return
    batch = random.sample(memory, batch_size)
    states, actions, rewards, next_states, dones = zip(*batch)
    states = torch.tensor(states, dtype=torch.float32)
    actions = torch.tensor(actions, dtype=torch.int64)
    rewards = torch.tensor(rewards, dtype=torch.float32)
    next_states = torch.tensor(next_states, dtype=torch.float32)
    dones = torch.tensor(dones, dtype=torch.float32)

    current_q_values = model(states).gather(1, actions.unsqueeze(1)).squeeze(1)
    max_next_q_values = model(next_states).max(1)[0]
    target_q_values = rewards + (1 - dones) * DISCOUNT_FACTOR * max_next_q_values

    loss = criterion(current_q_values, target_q_values)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

# Training Loop
memory = []
for episode in range(EPISODES):
    board = reset_board()
    state = get_state(board)
    done = False
    while not done:
        action = choose_action(state, EPSILON)
        row, col = divmod(action, GRID_SIZE)
        if board[row, col] != 0:
            continue
        board[row, col] = -1  # AI move
        winner = check_winner(board)
        if winner is not None:
            reward = 1 if winner == -1 else -1
            memory.append((state, action, reward, get_state(board), True))
            done = True
            break
        player_action = random.choice(np.where(board.flatten() == 0)[0])  # Random player move
        row, col = divmod(player_action, GRID_SIZE)
        board[row, col] = 1
        winner = check_winner(board)
        reward = -1 if winner == 1 else 0
        memory.append((state, action, reward, get_state(board), winner is not None))
        state = get_state(board)
        done = winner is not None
    train_step(memory, BATCH_SIZE)
    EPSILON = max(MIN_EPSILON, EPSILON * EPSILON_DECAY)

# Play with the AI
board = reset_board()
draw_lines()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            row, col = y // SQUARE_SIZE, x // SQUARE_SIZE
            if board[row, col] == 0:
                board[row, col] = 1
                winner = check_winner(board)
                if winner is not None:
                    print(f"Winner: {'Player' if winner == 1 else 'AI' if winner == -1 else 'Draw'}")
                    board = reset_board()
                else:
                    state = get_state(board)
                    action = choose_action(state, 0)
                    ai_row, ai_col = divmod(action, GRID_SIZE)
                    board[ai_row, ai_col] = -1
                    winner = check_winner(board)
                    if winner is not None:
                        print(f"Winner: {'Player' if winner == 1 else 'AI' if winner == -1 else 'Draw'}")
                        board = reset_board()
                screen.fill(BG_COLOR)
                draw_lines()
                draw_figures(board)
    pygame.display.update()

pygame.quit()
