interface Props {
  id: string
  /** Repo path of the file, e.g. "charts/s3-openness.json". */
  sourcePath?: string
  errors: string[]
}

/** Shown instead of a chart when its file breaks the rules in charts/SCHEMA.md. */
export function ChartError({ id, sourcePath, errors }: Props) {
  const path = sourcePath ?? `charts/${id}.json`
  return (
    <figure className="chart chart-has-error" id={`chart-${id}`} data-state="error">
      <div className="chart-error" role="alert">
        <p className="chart-error-title">
          <span className="chart-error-icon" aria-hidden="true">
            !
          </span>
          This chart cannot be shown
        </p>
        <p>
          The file <code>{path}</code> does not follow <code>charts/SCHEMA.md</code>:
        </p>
        <ul>
          {errors.map((e, i) => (
            <li key={i}>{e}</li>
          ))}
        </ul>
        <p className="chart-error-fix">
          Fix the file, then run <code>python3 scripts/validate_charts.py</code> and build again.
        </p>
      </div>
    </figure>
  )
}
