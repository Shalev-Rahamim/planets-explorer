from fastapi import APIRouter, Query, Request
from dependencies import data_service, templates
from fastapi.responses import StreamingResponse
import io

router = APIRouter()


@router.get("/data")
async def data_explorer(
    request: Request,
    cols: list = Query(None),
    filter_col: str = None,
    op: str = None,
    value: str = None,
    limit: int = 20,
):
    all_columns = data_service._get_df().columns.tolist()
    methods_list = data_service._get_unique_values("method")
    cols_str = ",".join(cols) if cols else None

    error_message = None
    filtered_df = data_service._get_df()

    # Filter Execution
    try:
        filtered_df = data_service._filter_data(
            cols=cols_str, filter_col=filter_col, op=op, value=value, limit=limit
        )
    except ValueError as e:
        error_message = str(e)
        filtered_df = filtered_df.head(limit)

    # Rename Columns
    rename_map = {
        "number": "Planets in System",
        "distance": "Distance (pc)",
        "mass": "Mass (Jupiter Mass - MJ)",
        "orbital_period": "Orbital Period (Days)",
    }
    filtered_df = filtered_df.rename(
        columns={k: v for k, v in rename_map.items() if k in filtered_df.columns}
    )
    filtered_df.columns = [c.replace("_", " ").title() for c in filtered_df.columns]

    # HTML Conversion
    table_html = filtered_df.to_html(
        classes="table table-striped table-hover",
        index=False,
        na_rep="-",
        justify="left",
    )

    return templates.TemplateResponse(
        "data.html",
        {
            "request": request,
            "title": "Custom Data Explorer",
            "active_page": "data",
            "table_html": table_html,
            "count": len(filtered_df),
            "all_columns": all_columns,
            "methods_list": methods_list,
            "selected_cols": cols or all_columns,
            "selected_filter_col": filter_col,
            "selected_op": op,
            "selected_value": value,
            "error_message": error_message,
        },
    )


@router.get("/export/csv")
async def export_csv():
    df = data_service._get_df()
    stream = io.StringIO()
    df.to_csv(stream, index=False)
    response = StreamingResponse(iter([stream.getvalue()]), media_type="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=planets_data.csv"
    return response
