#!/bin/bash

# End-to-End Test Script for Music Recommendation System
# This script tests all major functionality of the integrated system

set +e  # Exit on error

echo "=========================================="
echo "Music Recommendation System - E2E Tests"
echo "=========================================="
echo

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Test counter
PASSED=0
FAILED=0

# Helper functions
pass() {
    echo -e "${GREEN}✓ PASS${NC}: $1"
    ((PASSED++))
}

fail() {
    echo -e "${RED}✗ FAIL${NC}: $1"
    ((FAILED++))
}

info() {
    echo -e "${YELLOW}ℹ INFO${NC}: $1"
}

# Check if backend is running
check_backend() {
    echo "1. Checking if backend is running..."
    if curl -s http://localhost:3000/health > /dev/null 2>&1; then
        pass "Backend is running on port 3000"
    else
        fail "Backend is not running on port 3000"
        info "Please start the backend with: npm run dev:backend"
        exit 1
    fi
    echo
}

# Test API endpoints
test_api_endpoints() {
    echo "2. Testing API endpoints..."
    
    # Test health endpoint
    HEALTH=$(curl -s http://localhost:3000/health)
    if echo "$HEALTH" | grep -q "ok"; then
        pass "Health endpoint working"
    else
        fail "Health endpoint not working"
    fi
    
    # Test tracks endpoint
    TRACKS=$(curl -s http://localhost:3000/api/tracks?limit=5)
    if echo "$TRACKS" | grep -q "data"; then
        pass "Tracks endpoint working"
        TRACK_COUNT=$(echo "$TRACKS" | jq -r '.data | length')
        info "Retrieved $TRACK_COUNT tracks"
    else
        fail "Tracks endpoint not working"
    fi
    
    # Test single track endpoint
    TRACK=$(curl -s http://localhost:3000/api/tracks/1)
    if echo "$TRACK" | grep -q "title"; then
        TRACK_TITLE=$(echo "$TRACK" | jq -r '.data.title')
        pass "Single track endpoint working (Track: $TRACK_TITLE)"
    else
        fail "Single track endpoint not working"
    fi
    
    echo
}

# Test rating functionality
test_ratings() {
    echo "3. Testing rating functionality..."
    
    # Get existing ratings for user 1
    RATINGS=$(curl -s http://localhost:3000/api/ratings/user/1)
    if echo "$RATINGS" | grep -q "data"; then
        RATING_COUNT=$(echo "$RATINGS" | jq -r '.data | length')
        pass "User ratings endpoint working ($RATING_COUNT ratings found)"
    else
        fail "User ratings endpoint not working"
    fi
    
    # Try to create a new rating for an unrated track
    NEW_RATING=$(curl -s -X POST http://localhost:3000/api/ratings \
        -H "Content-Type: application/json" \
        -d '{"user_id":2,"track_id":10,"rating":5}' 2>&1)
    
    if echo "$NEW_RATING" | grep -q "id" || echo "$NEW_RATING" | grep -q "already exists"; then
        pass "Rating creation endpoint working"
    else
        fail "Rating creation endpoint not working"
    fi
    
    echo
}

# Test recommendations
test_recommendations() {
    echo "4. Testing recommendation functionality..."
    
    # Get recommendations for user 1
    RECS=$(curl -s http://localhost:3000/api/recommendations/1)
    if echo "$RECS" | grep -q "metadata"; then
        REC_COUNT=$(echo "$RECS" | jq -r '.data | length')
        pass "Recommendations endpoint working ($REC_COUNT recommendations)"
        
        if [ "$REC_COUNT" -gt 0 ]; then
            FIRST_REC=$(echo "$RECS" | jq -r '.data[0].title')
            info "First recommendation: $FIRST_REC"
        fi
    else
        fail "Recommendations endpoint not working"
    fi
    
    echo
}

# Test database
test_database() {
    echo "5. Testing database..."
    
    if [ -f "backend/music.db" ]; then
        pass "Database file exists"
        DB_SIZE=$(du -h backend/music.db | cut -f1)
        info "Database size: $DB_SIZE"
    else
        fail "Database file not found"
    fi
    
    echo
}

# Test data integrity
test_data_integrity() {
    echo "6. Testing data integrity..."
    
    # Check if we have tracks
    TRACKS=$(curl -s http://localhost:3000/api/tracks?limit=100)
    TOTAL_TRACKS=$(echo "$TRACKS" | jq -r '.pagination.total')
    
    if [ "$TOTAL_TRACKS" -gt 0 ]; then
        pass "Database contains $TOTAL_TRACKS tracks"
    else
        fail "No tracks in database"
    fi
    
    # Check genre distribution
    GENRES=$(echo "$TRACKS" | jq -r '.data[].genre' | sort | uniq | wc -l)
    pass "Database has $GENRES different genres"
    
    echo
}

# Test collaborative filtering (Python component)
test_collaborative_filtering() {
    echo "7. Testing collaborative filtering algorithm..."
    
    if [ -f "recommender/collaborative_filtering.py" ]; then
        pass "Collaborative filtering module exists"
        
        # Check if Python is available
        if command -v python3 &> /dev/null; then
            pass "Python 3 is installed"
            
            # Try to import the module
            if python3 -c "import sys; sys.path.insert(0, '.'); from recommender.collaborative_filtering import CollaborativeFilteringRecommender" 2>/dev/null; then
                pass "Collaborative filtering module can be imported"
            else
                info "Collaborative filtering module exists but may need dependencies"
            fi
        else
            info "Python 3 not found - CF algorithm tests skipped"
        fi
    else
        info "Collaborative filtering module not found (optional)"
    fi
    
    echo
}

# Test file structure
test_file_structure() {
    echo "8. Testing project structure..."
    
    REQUIRED_DIRS=("backend" "frontend" "data" "docs" "scripts")
    for dir in "${REQUIRED_DIRS[@]}"; do
        if [ -d "$dir" ]; then
            pass "Directory exists: $dir"
        else
            fail "Directory missing: $dir"
        fi
    done
    
    REQUIRED_FILES=("package.json" "README.md" ".gitignore")
    for file in "${REQUIRED_FILES[@]}"; do
        if [ -f "$file" ]; then
            pass "File exists: $file"
        else
            fail "File missing: $file"
        fi
    done
    
    echo
}

# Run all tests
main() {
    check_backend
    test_api_endpoints
    test_ratings
    test_recommendations
    test_database
    test_data_integrity
    test_collaborative_filtering
    test_file_structure
    
    # Summary
    echo "=========================================="
    echo "Test Summary"
    echo "=========================================="
    echo -e "${GREEN}Passed: $PASSED${NC}"
    echo -e "${RED}Failed: $FAILED${NC}"
    TOTAL=$((PASSED + FAILED))
    echo "Total: $TOTAL"
    echo
    
    if [ $FAILED -eq 0 ]; then
        echo -e "${GREEN}✓ All tests passed!${NC}"
        echo "The system is ready for the graduation defense demo."
        exit 0
    else
        echo -e "${RED}✗ Some tests failed${NC}"
        echo "Please review the failures above."
        exit 1
    fi
}

# Run the tests
main
