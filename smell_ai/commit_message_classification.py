newfeature_keywords = {'new', 'feature','feat:', 'add', 'creat', 'introduc', 'implement'}
bugfixing_keywords = {'fix', 'repair', 'error', 'bug', 'issue', 'exception'}
enhancement_keywords = {'updat','chang','switch', 'optimiz', 'improv','edit','compatibl', 'adapt', 'updt','allow','revise','modif', 'upgrad', 'export', 'remov', 'integrat', 'support', 'enhanc', 'replac', 'includ', 'expos', 'generat', 'migrat'}
refactoring_keywords = {'renam','restructur', 'decoupl','reorganiz','rewrit', 'rm', 'refact','rework', 'ren:', 'clean', 'polish', 'mov', 'extract', 'reorder', 're-order', 'merg'}

import pandas as pd
def get_commit_goals(commit_message):
    msg = commit_message.lower()
    goals = {
        "new_feature": int(any(k in msg for k in newfeature_keywords)),
        "bug_fixing": int(any(k in msg for k in bugfixing_keywords)),
        "enhancement": int(any(k in msg for k in enhancement_keywords)),
        "refactoring": int(any(k in msg for k in refactoring_keywords))
    }
    return goals

def get_first_commit_goal(commit_message):
    msg = commit_message.lower()
    # check for every word the first occurrence of the goal
    for i, word in enumerate(msg.split()):
        if any(k in word for k in newfeature_keywords):
            return "new_feature"
        if any(k in word for k in bugfixing_keywords):
            return "bug_fixing"
        if any(k in word for k in enhancement_keywords):
            return "enhancement"
        if any(k in word for k in refactoring_keywords):
            return "refactoring"
    return "other"



def classify_commits(mode):
    df = pd.read_csv(f'{mode}_filtered_removing_output_results.csv')
    df = df[df['new_change_type'] =='MODIFY']
    for index, row in df.iterrows():
        goals = get_commit_goals(row['new_commit_message'])
        for goal, value in goals.items():
            df.at[index, goal] = value
        df.at[index, 'first_commit_goal'] = get_first_commit_goal(row['new_commit_message'])

    df.to_csv(f'{mode}_filtered_removing_output_results.csv', index=False)

def main():
    for mode in ["small","medium","large"]:
        classify_commits(mode)

if __name__ == "__main__":
    main()