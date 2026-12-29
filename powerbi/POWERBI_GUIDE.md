# Power BI dashboard kaise kholen

1. Power BI Desktop (latest, Windows) install karein.
2. Power BI ke CSV tables `powerbi\data` folder mein hain (original data ka snapshot).
3. Agar PBIP/PBIR option off ho: File > Options > Preview features mein "Power BI Project (.pbip)", "TMDL" aur "enhanced report format (PBIR)" on karke restart karein.
4. `powerbi\Warehouse.pbip` kholein.
5. Folder alag ho to: Transform data > Edit parameters > `DataFolder` = `powerbi\data` folder ka poora path (end mein `\` zaroori).
6. **Refresh** dabayein. Pehli baar visuals khali dikhenge jab tak refresh na ho.
7. (Optional) View > Themes > Browse > `theme.json`. Phir File > Save as > `.pbix`.

Note: ye project files code se bani hain aur Power BI Desktop mein test NAHI hui hain (build machine Linux thi).
Agar PBIP na khule to manual tareeka: Get data > Text/CSV se `powerbi\data` ki 4 files load karein,
relationships banayein (fact_sales.date > dim_date.date, item_code > dim_item, supplier_id > dim_supplier),
phir `DAX_measures.dax` se measures ek-ek karke add karein.

## Pages
1. Executive Summary: KPI cards, monthly trend, item type, yearly average
2. Supplier Analysis: supplier ranking aur share
3. Product Analysis: SKU level table
