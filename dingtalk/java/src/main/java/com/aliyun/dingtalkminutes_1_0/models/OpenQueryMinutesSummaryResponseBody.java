// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class OpenQueryMinutesSummaryResponseBody extends TeaModel {
    @NameInMap("currentTemplate")
    public OpenQueryMinutesSummaryResponseBodyCurrentTemplate currentTemplate;

    @NameInMap("fullSummary")
    public String fullSummary;

    @NameInMap("generatingStatus")
    public String generatingStatus;

    @NameInMap("textGenerationInfo")
    public OpenQueryMinutesSummaryResponseBodyTextGenerationInfo textGenerationInfo;

    @NameInMap("visualGenerationInfo")
    public OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo visualGenerationInfo;

    public static OpenQueryMinutesSummaryResponseBody build(java.util.Map<String, ?> map) throws Exception {
        OpenQueryMinutesSummaryResponseBody self = new OpenQueryMinutesSummaryResponseBody();
        return TeaModel.build(map, self);
    }

    public OpenQueryMinutesSummaryResponseBody setCurrentTemplate(OpenQueryMinutesSummaryResponseBodyCurrentTemplate currentTemplate) {
        this.currentTemplate = currentTemplate;
        return this;
    }
    public OpenQueryMinutesSummaryResponseBodyCurrentTemplate getCurrentTemplate() {
        return this.currentTemplate;
    }

    public OpenQueryMinutesSummaryResponseBody setFullSummary(String fullSummary) {
        this.fullSummary = fullSummary;
        return this;
    }
    public String getFullSummary() {
        return this.fullSummary;
    }

    public OpenQueryMinutesSummaryResponseBody setGeneratingStatus(String generatingStatus) {
        this.generatingStatus = generatingStatus;
        return this;
    }
    public String getGeneratingStatus() {
        return this.generatingStatus;
    }

    public OpenQueryMinutesSummaryResponseBody setTextGenerationInfo(OpenQueryMinutesSummaryResponseBodyTextGenerationInfo textGenerationInfo) {
        this.textGenerationInfo = textGenerationInfo;
        return this;
    }
    public OpenQueryMinutesSummaryResponseBodyTextGenerationInfo getTextGenerationInfo() {
        return this.textGenerationInfo;
    }

    public OpenQueryMinutesSummaryResponseBody setVisualGenerationInfo(OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo visualGenerationInfo) {
        this.visualGenerationInfo = visualGenerationInfo;
        return this;
    }
    public OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo getVisualGenerationInfo() {
        return this.visualGenerationInfo;
    }

    public static class OpenQueryMinutesSummaryResponseBodyCurrentTemplate extends TeaModel {
        @NameInMap("summaryTemplateId")
        public String summaryTemplateId;

        @NameInMap("summaryTemplateType")
        public String summaryTemplateType;

        public static OpenQueryMinutesSummaryResponseBodyCurrentTemplate build(java.util.Map<String, ?> map) throws Exception {
            OpenQueryMinutesSummaryResponseBodyCurrentTemplate self = new OpenQueryMinutesSummaryResponseBodyCurrentTemplate();
            return TeaModel.build(map, self);
        }

        public OpenQueryMinutesSummaryResponseBodyCurrentTemplate setSummaryTemplateId(String summaryTemplateId) {
            this.summaryTemplateId = summaryTemplateId;
            return this;
        }
        public String getSummaryTemplateId() {
            return this.summaryTemplateId;
        }

        public OpenQueryMinutesSummaryResponseBodyCurrentTemplate setSummaryTemplateType(String summaryTemplateType) {
            this.summaryTemplateType = summaryTemplateType;
            return this;
        }
        public String getSummaryTemplateType() {
            return this.summaryTemplateType;
        }

    }

    public static class OpenQueryMinutesSummaryResponseBodyTextGenerationInfo extends TeaModel {
        @NameInMap("reason")
        public String reason;

        @NameInMap("state")
        public String state;

        @NameInMap("terminal")
        public Boolean terminal;

        public static OpenQueryMinutesSummaryResponseBodyTextGenerationInfo build(java.util.Map<String, ?> map) throws Exception {
            OpenQueryMinutesSummaryResponseBodyTextGenerationInfo self = new OpenQueryMinutesSummaryResponseBodyTextGenerationInfo();
            return TeaModel.build(map, self);
        }

        public OpenQueryMinutesSummaryResponseBodyTextGenerationInfo setReason(String reason) {
            this.reason = reason;
            return this;
        }
        public String getReason() {
            return this.reason;
        }

        public OpenQueryMinutesSummaryResponseBodyTextGenerationInfo setState(String state) {
            this.state = state;
            return this;
        }
        public String getState() {
            return this.state;
        }

        public OpenQueryMinutesSummaryResponseBodyTextGenerationInfo setTerminal(Boolean terminal) {
            this.terminal = terminal;
            return this;
        }
        public Boolean getTerminal() {
            return this.terminal;
        }

    }

    public static class OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo extends TeaModel {
        @NameInMap("reason")
        public String reason;

        @NameInMap("state")
        public String state;

        @NameInMap("terminal")
        public Boolean terminal;

        public static OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo build(java.util.Map<String, ?> map) throws Exception {
            OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo self = new OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo();
            return TeaModel.build(map, self);
        }

        public OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo setReason(String reason) {
            this.reason = reason;
            return this;
        }
        public String getReason() {
            return this.reason;
        }

        public OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo setState(String state) {
            this.state = state;
            return this;
        }
        public String getState() {
            return this.state;
        }

        public OpenQueryMinutesSummaryResponseBodyVisualGenerationInfo setTerminal(Boolean terminal) {
            this.terminal = terminal;
            return this;
        }
        public Boolean getTerminal() {
            return this.terminal;
        }

    }

}
