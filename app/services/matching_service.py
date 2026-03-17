def calculate_match_score(user, target):

    score = 0

    # skills match
    common_skills = set(user.skills) & set(target.skills)
    score += len(common_skills) * 10

    # industry match
    if user.industry == target.industry:
        score += 25

    # role complement
    if user.role != target.role:
        score += 20

    # commitment match
    if user.commitment == target.commitment:
        score += 15

    # location match
    if user.location == target.location:
        score += 10

    return score