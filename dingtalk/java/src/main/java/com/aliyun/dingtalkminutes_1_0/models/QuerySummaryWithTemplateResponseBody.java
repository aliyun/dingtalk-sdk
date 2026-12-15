// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QuerySummaryWithTemplateResponseBody extends TeaModel {
    @NameInMap("generatingStatus")
    public String generatingStatus;

    @NameInMap("summaryText")
    public String summaryText;

    @NameInMap("textGenerationInfo")
    public QuerySummaryWithTemplateResponseBodyTextGenerationInfo textGenerationInfo;

    @NameInMap("visualGeneratingStatus")
    public String visualGeneratingStatus;

    @NameInMap("visualGenerationInfo")
    public QuerySummaryWithTemplateResponseBodyVisualGenerationInfo visualGenerationInfo;

    public static QuerySummaryWithTemplateResponseBody build(java.util.Map<String, ?> map) throws Exception {
        QuerySummaryWithTemplateResponseBody self = new QuerySummaryWithTemplateResponseBody();
        return TeaModel.build(map, self);
    }

    public QuerySummaryWithTemplateResponseBody setGeneratingStatus(String generatingStatus) {
        this.generatingStatus = generatingStatus;
        return this;
    }
    public String getGeneratingStatus() {
        return this.generatingStatus;
    }

    public QuerySummaryWithTemplateResponseBody setSummaryText(String summaryText) {
        this.summaryText = summaryText;
        return this;
    }
    public String getSummaryText() {
        return this.summaryText;
    }

    public QuerySummaryWithTemplateResponseBody setTextGenerationInfo(QuerySummaryWithTemplateResponseBodyTextGenerationInfo textGenerationInfo) {
        this.textGenerationInfo = textGenerationInfo;
        return this;
    }
    public QuerySummaryWithTemplateResponseBodyTextGenerationInfo getTextGenerationInfo() {
        return this.textGenerationInfo;
    }

    public QuerySummaryWithTemplateResponseBody setVisualGeneratingStatus(String visualGeneratingStatus) {
        this.visualGeneratingStatus = visualGeneratingStatus;
        return this;
    }
    public String getVisualGeneratingStatus() {
        return this.visualGeneratingStatus;
    }

    public QuerySummaryWithTemplateResponseBody setVisualGenerationInfo(QuerySummaryWithTemplateResponseBodyVisualGenerationInfo visualGenerationInfo) {
        this.visualGenerationInfo = visualGenerationInfo;
        return this;
    }
    public QuerySummaryWithTemplateResponseBodyVisualGenerationInfo getVisualGenerationInfo() {
        return this.visualGenerationInfo;
    }

    public static class QuerySummaryWithTemplateResponseBodyTextGenerationInfo extends TeaModel {
        @NameInMap("reason")
        public String reason;

        @NameInMap("state")
        public String state;

        @NameInMap("terminal")
        public Boolean terminal;

        public static QuerySummaryWithTemplateResponseBodyTextGenerationInfo build(java.util.Map<String, ?> map) throws Exception {
            QuerySummaryWithTemplateResponseBodyTextGenerationInfo self = new QuerySummaryWithTemplateResponseBodyTextGenerationInfo();
            return TeaModel.build(map, self);
        }

        public QuerySummaryWithTemplateResponseBodyTextGenerationInfo setReason(String reason) {
            this.reason = reason;
            return this;
        }
        public String getReason() {
            return this.reason;
        }

        public QuerySummaryWithTemplateResponseBodyTextGenerationInfo setState(String state) {
            this.state = state;
            return this;
        }
        public String getState() {
            return this.state;
        }

        public QuerySummaryWithTemplateResponseBodyTextGenerationInfo setTerminal(Boolean terminal) {
            this.terminal = terminal;
            return this;
        }
        public Boolean getTerminal() {
            return this.terminal;
        }

    }

    public static class QuerySummaryWithTemplateResponseBodyVisualGenerationInfo extends TeaModel {
        @NameInMap("reason")
        public String reason;

        @NameInMap("state")
        public String state;

        @NameInMap("terminal")
        public Boolean terminal;

        public static QuerySummaryWithTemplateResponseBodyVisualGenerationInfo build(java.util.Map<String, ?> map) throws Exception {
            QuerySummaryWithTemplateResponseBodyVisualGenerationInfo self = new QuerySummaryWithTemplateResponseBodyVisualGenerationInfo();
            return TeaModel.build(map, self);
        }

        public QuerySummaryWithTemplateResponseBodyVisualGenerationInfo setReason(String reason) {
            this.reason = reason;
            return this;
        }
        public String getReason() {
            return this.reason;
        }

        public QuerySummaryWithTemplateResponseBodyVisualGenerationInfo setState(String state) {
            this.state = state;
            return this;
        }
        public String getState() {
            return this.state;
        }

        public QuerySummaryWithTemplateResponseBodyVisualGenerationInfo setTerminal(Boolean terminal) {
            this.terminal = terminal;
            return this;
        }
        public Boolean getTerminal() {
            return this.terminal;
        }

    }

}
