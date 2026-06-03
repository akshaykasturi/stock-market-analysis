-- 1st query

 SELECT "index","Total Return %"
FROM Stock_returns
ORDER BY "Total Return %" DESC
LIMIT 5

-- 2nd query

 SELECT "index","Total Return %"
    FROM Stock_returns
    ORDER BY "Total Return %" ASC
    LIMIT 5

-- 3rd query

SELECT "index","Total Return %"
 FROM Stock_returns
 WHERE  "Total Return %" > (
    SELECT "Total Return %"
    FROM stock_returns
    where "index" = "^NSEI" )
ORDER BY "Total Return %" DESC

--4th Query

    SELECT "Sector","Avg_Return","Avg_Volatility","Avg_Risk_Adjusted"
    from Sector_analysis
    order by "Avg_Return" DESC            

--5th Query

SELECT sector,"index","Total Return %","Volatility %","Return per Unit Risk"
from Stock_summary
where "index" not in ("^NSEI","^BSESN")
group by Sector
having "Return per Unit Risk" = max("Return per Unit Risk")
order by "Return per Unit Risk" DESC