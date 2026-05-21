
import pytest
import pandas as pd
import json
import os


from analyzer import load_data, analyze_data, save_report


# ──────────────────────────────────────────
# pytest fixture：create a reusable fake DataFrame
# ──────────────────────────────────────────
@pytest.fixture
def sample_df():
    """create a small test DataFrame (not dependent on real files)"""
    data = {
        "Name":   ["S. Zhang", "S. Li", "Maria", "John", "W. Wang"],
        "Email":   ["a@test.com", "b@test.com", "c@test.com", "d@test.com", "e@test.com"],
        "Join Date": ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"],
        "Country":   ["China", "USA", "USA", "USA", "China"],
        "Completion Status": ["Completed", "Not Completed", "Completed", "Completed", "Completed"],
    }
    return pd.DataFrame(data)


# ──────────────────────────────────────────
# test 1：load_data() can read CSV files correctly
# ──────────────────────────────────────────
def test_load_data_returns_dataframe(tmp_path):
    """
    tmp_path is the temporary directory provided by pytest, which will be automatically deleted after the test
    Approach: Create a temporary CSV file and test if load_data can read it correctly
    """
    # create a temporary CSV file with the required columns
    csv_content = "Name,Email,Join Date,Country,Completion Status\nS. Zhang,a@test.com,2024-01-01,China,Completed\n"
    csv_file = tmp_path / "test.csv"
    csv_file.write_text(csv_content, encoding="utf-8-sig")

    df = load_data(str(csv_file))

    assert isinstance(df, pd.DataFrame)   
    assert len(df) == 1                   
    assert "Name" in df.columns           


def test_load_data_raises_on_missing_column(tmp_path):
    """
    Test: If CSV is missing required columns, load_data should raise ValueError
    """
    bad_csv = "Name,Email\nS. Zhang,a@test.com\n"
    csv_file = tmp_path / "bad.csv"  
    csv_file.write_text(bad_csv, encoding="utf-8-sig")

    with pytest.raises(ValueError):
        load_data(str(csv_file))


# ──────────────────────────────────────────
# test 2：analyze_data() can analyze the DataFrame correctly
# ──────────────────────────────────────────
def test_analyze_total_students(sample_df):
    """test total student count"""
    result = analyze_data(sample_df)
    assert result["total_students"] == 5


def test_analyze_country_counts(sample_df):
    """test student count by country: 2 from China, 3 from USA"""
    result = analyze_data(sample_df)
    assert result["country_counts"]["China"] == 2
    assert result["country_counts"]["USA"] == 3


def test_analyze_completion_rate(sample_df):
    """
    test completion rate: 4 out of 5 students completed → completion rate = 0.8
    """
    result = analyze_data(sample_df)
    assert result["completion_rate"] == 0.8


def test_analyze_completed_counts(sample_df):
    """test completed and not completed counts"""
    result = analyze_data(sample_df)
    assert result["completed_count"] == 4
    assert result["not_completed_count"] == 1


def test_analyze_completion_rate_all_complete():
    """boundary test: all students completed, completion rate should be 1.0"""
    df = pd.DataFrame({
        "Name": ["A", "B"],
        "Email": ["a@b.com", "c@d.com"],
        "Join Date": ["2024-01-01", "2024-01-02"],
        "Country": ["China", "China"],
        "Completion Status": ["Completed", "Completed"],
    })
    result = analyze_data(df)
    assert result["completion_rate"] == 1.0


def test_analyze_completion_rate_none_complete():
    """boundary test: no students completed, completion rate should be 0.0"""
    df = pd.DataFrame({
        "Name": ["A", "B"],
        "Email": ["a@b.com", "c@d.com"],
        "Join Date": ["2024-01-01", "2024-01-02"],
        "Country": ["China", "USA"],
        "Completion Status": ["Not Completed", "Not Completed"],
    })
    result = analyze_data(df)
    assert result["completion_rate"] == 0.0


# ──────────────────────────────────────────
# test 3：save_report() can create a valid JSON file
# ──────────────────────────────────────────
def test_save_report_creates_file(tmp_path, sample_df):
    """test that save_report can create a JSON file"""
    report = analyze_data(sample_df)
    output_file = str(tmp_path / "report.json")

    save_report(report, output_file)

    assert os.path.exists(output_file)  


def test_save_report_content_is_valid_json(tmp_path, sample_df):
    """test that the generated JSON file content is correct"""
    report = analyze_data(sample_df)
    output_file = str(tmp_path / "report.json")
    save_report(report, output_file)

    with open(output_file, "r", encoding="utf-8") as f:
        loaded = json.load(f)

    # check that the values in the loaded JSON match the original report
    assert loaded["total_students"] == report["total_students"]
    assert loaded["completion_rate"] == report["completion_rate"]