// Test script to verify frontend signup validation
// This simulates the validation that happens in the signup page

function testPasswordStrength(password) {
    // Check for minimum length
    if (password.length < 8) {
        return { valid: false, error: 'Password must be at least 8 characters' };
    }

    // Check for uppercase, lowercase, digit, and special character
    const hasUpperCase = /[A-Z]/.test(password);
    const hasLowerCase = /[a-z]/.test(password);
    const hasDigit = /\d/.test(password);
    const hasSpecialChar = /[!@#$%^&*(),.?":{}|<>]/.test(password);

    if (!hasUpperCase) {
        return { valid: false, error: 'Password must contain at least one uppercase letter' };
    }

    if (!hasLowerCase) {
        return { valid: false, error: 'Password must contain at least one lowercase letter' };
    }

    if (!hasDigit) {
        return { valid: false, error: 'Password must contain at least one digit' };
    }

    if (!hasSpecialChar) {
        return { valid: false, error: 'Password must contain at least one special character' };
    }

    return { valid: true, error: '' };
}

function testUsernameLength(username) {
    if (username.length < 3 || username.length > 30) {
        return { valid: false, error: 'Username must be between 3 and 30 characters' };
    }
    return { valid: true, error: '' };
}

// Test cases
console.log('Testing password validation...\n');

const testPasswords = [
    'weak',                    // Too short
    'password123',            // No uppercase or special char
    'PASSWORD123',            // No lowercase or special char
    'Password',               // No digit or special char
    'Password123',            // No special char
    'Password123!',           // Valid: meets all requirements
    'MyStr0ng!Pass'           // Valid: meets all requirements
];

testPasswords.forEach(pwd => {
    const result = testPasswordStrength(pwd);
    console.log(`Password: "${pwd}" -> Valid: ${result.valid}, Error: "${result.error}"`);
});

console.log('\nTesting username validation...\n');

const testUsernames = [
    'ab',         // Too short
    'a',          // Too short
    'validuser',  // Valid
    'this_is_a_reasonably_long_username', // Valid
    'this_username_is_way_too_long_and_should_fail_validation_due_to_being_over_30_chars' // Too long
];

testUsernames.forEach(username => {
    const result = testUsernameLength(username);
    console.log(`Username: "${username}" -> Valid: ${result.valid}, Error: "${result.error}"`);
});

console.log('\nAll validation tests completed!');
console.log('\nSummary of requirements:');
console.log('- Password: At least 8 characters with uppercase, lowercase, digit, and special character');
console.log('- Username: Between 3 and 30 characters');
console.log('- Email: Standard email format (validated by browser)');