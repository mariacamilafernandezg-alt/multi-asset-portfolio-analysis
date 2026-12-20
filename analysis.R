# Run from the repository root with Rscript analysis.R
d <- read.csv("data/returns.csv")
assets <- c("IVV","AGG","IAU","cash")
stopifnot(identical(names(d)[-1],assets), all(is.finite(as.matrix(d))),
          identical(d$year,2022:2025))
x <- as.matrix(d[assets])/100
# Rows are reset to target weights each January.
w <- rbind(proposed=c(.50,.30,.10,.10), benchmark=c(.60,.40,0,0),
           gold_to_cash=c(.50,.30,0,.20))
colnames(w) <- assets
stopifnot(all(abs(rowSums(w)-1)<1e-10), all(w>=0))
r <- x %*% t(w)
wealth <- 500000 * apply(1+r,2,cumprod)
# Annual return difference in percentage points, not compounded attribution.
drivers <- sweep(x,2,w[1,]-w[2,],"*")*100
stopifnot(max(abs(rowSums(drivers)-100*(r[,1]-r[,2])))<1e-8)
dir.create("results",showWarnings=FALSE)
save_table <- function(a,name) write.csv(data.frame(year=d$year,round(a,4)),
  paste0("results/",name,".csv"),row.names=FALSE)
save_table(r*100,"annual_pct")
save_table(wealth,"wealth_usd")
save_table(drivers,"active_pp")
print(wealth)
