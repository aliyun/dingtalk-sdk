// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianTaskResponseBody extends TeaModel {
    @NameInMap("result")
    public GetKanjianTaskResponseBodyResult result;

    public static GetKanjianTaskResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianTaskResponseBody self = new GetKanjianTaskResponseBody();
        return TeaModel.build(map, self);
    }

    public GetKanjianTaskResponseBody setResult(GetKanjianTaskResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public GetKanjianTaskResponseBodyResult getResult() {
        return this.result;
    }

    public static class GetKanjianTaskResponseBodyResultReportFieldsOptions extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>每位顾客进店都有打招呼</p>
         */
        @NameInMap("description")
        public String description;

        /**
         * <strong>example:</strong>
         * <p>已迎宾</p>
         */
        @NameInMap("name")
        public String name;

        public static GetKanjianTaskResponseBodyResultReportFieldsOptions build(java.util.Map<String, ?> map) throws Exception {
            GetKanjianTaskResponseBodyResultReportFieldsOptions self = new GetKanjianTaskResponseBodyResultReportFieldsOptions();
            return TeaModel.build(map, self);
        }

        public GetKanjianTaskResponseBodyResultReportFieldsOptions setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public GetKanjianTaskResponseBodyResultReportFieldsOptions setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

    }

    public static class GetKanjianTaskResponseBodyResultReportFields extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>f2</p>
         */
        @NameInMap("id")
        public String id;

        /**
         * <strong>example:</strong>
         * <p>迎宾情况</p>
         */
        @NameInMap("label")
        public String label;

        @NameInMap("listVisible")
        public Boolean listVisible;

        @NameInMap("options")
        public java.util.List<GetKanjianTaskResponseBodyResultReportFieldsOptions> options;

        /**
         * <strong>example:</strong>
         * <p>是否对每位进店顾客打招呼</p>
         */
        @NameInMap("requirement")
        public String requirement;

        /**
         * <strong>example:</strong>
         * <p>single_select</p>
         */
        @NameInMap("type")
        public String type;

        public static GetKanjianTaskResponseBodyResultReportFields build(java.util.Map<String, ?> map) throws Exception {
            GetKanjianTaskResponseBodyResultReportFields self = new GetKanjianTaskResponseBodyResultReportFields();
            return TeaModel.build(map, self);
        }

        public GetKanjianTaskResponseBodyResultReportFields setId(String id) {
            this.id = id;
            return this;
        }
        public String getId() {
            return this.id;
        }

        public GetKanjianTaskResponseBodyResultReportFields setLabel(String label) {
            this.label = label;
            return this;
        }
        public String getLabel() {
            return this.label;
        }

        public GetKanjianTaskResponseBodyResultReportFields setListVisible(Boolean listVisible) {
            this.listVisible = listVisible;
            return this;
        }
        public Boolean getListVisible() {
            return this.listVisible;
        }

        public GetKanjianTaskResponseBodyResultReportFields setOptions(java.util.List<GetKanjianTaskResponseBodyResultReportFieldsOptions> options) {
            this.options = options;
            return this;
        }
        public java.util.List<GetKanjianTaskResponseBodyResultReportFieldsOptions> getOptions() {
            return this.options;
        }

        public GetKanjianTaskResponseBodyResultReportFields setRequirement(String requirement) {
            this.requirement = requirement;
            return this;
        }
        public String getRequirement() {
            return this.requirement;
        }

        public GetKanjianTaskResponseBodyResultReportFields setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class GetKanjianTaskResponseBodyResultSubTasks extends TeaModel {
        /**
         * <strong>example:</strong>
         * <p>is the shelf tidy</p>
         */
        @NameInMap("instruction")
        public String instruction;

        /**
         * <strong>example:</strong>
         * <p>shelf-check</p>
         */
        @NameInMap("name")
        public String name;

        @NameInMap("options")
        public java.util.List<String> options;

        /**
         * <strong>example:</strong>
         * <p>item0001</p>
         */
        @NameInMap("taskId")
        public String taskId;

        /**
         * <strong>example:</strong>
         * <p>judge</p>
         */
        @NameInMap("type")
        public String type;

        public static GetKanjianTaskResponseBodyResultSubTasks build(java.util.Map<String, ?> map) throws Exception {
            GetKanjianTaskResponseBodyResultSubTasks self = new GetKanjianTaskResponseBodyResultSubTasks();
            return TeaModel.build(map, self);
        }

        public GetKanjianTaskResponseBodyResultSubTasks setInstruction(String instruction) {
            this.instruction = instruction;
            return this;
        }
        public String getInstruction() {
            return this.instruction;
        }

        public GetKanjianTaskResponseBodyResultSubTasks setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public GetKanjianTaskResponseBodyResultSubTasks setOptions(java.util.List<String> options) {
            this.options = options;
            return this;
        }
        public java.util.List<String> getOptions() {
            return this.options;
        }

        public GetKanjianTaskResponseBodyResultSubTasks setTaskId(String taskId) {
            this.taskId = taskId;
            return this;
        }
        public String getTaskId() {
            return this.taskId;
        }

        public GetKanjianTaskResponseBodyResultSubTasks setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class GetKanjianTaskResponseBodyResult extends TeaModel {
        @NameInMap("adminUserIds")
        public java.util.List<String> adminUserIds;

        /**
         * <strong>example:</strong>
         * <p>manager1234</p>
         */
        @NameInMap("creatorUserId")
        public String creatorUserId;

        /**
         * <strong>example:</strong>
         * <p>check shelf and price tags</p>
         */
        @NameInMap("description")
        public String description;

        @NameInMap("executorUserIds")
        public java.util.List<String> executorUserIds;

        /**
         * <strong>example:</strong>
         * <p>1760000000000</p>
         */
        @NameInMap("gmtCreation")
        public Long gmtCreation;

        /**
         * <strong>example:</strong>
         * <p>1760000060000</p>
         */
        @NameInMap("gmtModification")
        public Long gmtModification;

        /**
         * <strong>example:</strong>
         * <p>daily-check</p>
         */
        @NameInMap("name")
        public String name;

        /**
         * <strong>example:</strong>
         * <p>summarize issues</p>
         */
        @NameInMap("reportContent")
        public String reportContent;

        @NameInMap("reportFields")
        public java.util.List<GetKanjianTaskResponseBodyResultReportFields> reportFields;

        /**
         * <strong>example:</strong>
         * <p>RUNNING</p>
         */
        @NameInMap("status")
        public String status;

        @NameInMap("subTasks")
        public java.util.List<GetKanjianTaskResponseBodyResultSubTasks> subTasks;

        /**
         * <strong>example:</strong>
         * <p>task0001</p>
         */
        @NameInMap("taskId")
        public String taskId;

        public static GetKanjianTaskResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetKanjianTaskResponseBodyResult self = new GetKanjianTaskResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetKanjianTaskResponseBodyResult setAdminUserIds(java.util.List<String> adminUserIds) {
            this.adminUserIds = adminUserIds;
            return this;
        }
        public java.util.List<String> getAdminUserIds() {
            return this.adminUserIds;
        }

        public GetKanjianTaskResponseBodyResult setCreatorUserId(String creatorUserId) {
            this.creatorUserId = creatorUserId;
            return this;
        }
        public String getCreatorUserId() {
            return this.creatorUserId;
        }

        public GetKanjianTaskResponseBodyResult setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public GetKanjianTaskResponseBodyResult setExecutorUserIds(java.util.List<String> executorUserIds) {
            this.executorUserIds = executorUserIds;
            return this;
        }
        public java.util.List<String> getExecutorUserIds() {
            return this.executorUserIds;
        }

        public GetKanjianTaskResponseBodyResult setGmtCreation(Long gmtCreation) {
            this.gmtCreation = gmtCreation;
            return this;
        }
        public Long getGmtCreation() {
            return this.gmtCreation;
        }

        public GetKanjianTaskResponseBodyResult setGmtModification(Long gmtModification) {
            this.gmtModification = gmtModification;
            return this;
        }
        public Long getGmtModification() {
            return this.gmtModification;
        }

        public GetKanjianTaskResponseBodyResult setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public GetKanjianTaskResponseBodyResult setReportContent(String reportContent) {
            this.reportContent = reportContent;
            return this;
        }
        public String getReportContent() {
            return this.reportContent;
        }

        public GetKanjianTaskResponseBodyResult setReportFields(java.util.List<GetKanjianTaskResponseBodyResultReportFields> reportFields) {
            this.reportFields = reportFields;
            return this;
        }
        public java.util.List<GetKanjianTaskResponseBodyResultReportFields> getReportFields() {
            return this.reportFields;
        }

        public GetKanjianTaskResponseBodyResult setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public GetKanjianTaskResponseBodyResult setSubTasks(java.util.List<GetKanjianTaskResponseBodyResultSubTasks> subTasks) {
            this.subTasks = subTasks;
            return this;
        }
        public java.util.List<GetKanjianTaskResponseBodyResultSubTasks> getSubTasks() {
            return this.subTasks;
        }

        public GetKanjianTaskResponseBodyResult setTaskId(String taskId) {
            this.taskId = taskId;
            return this;
        }
        public String getTaskId() {
            return this.taskId;
        }

    }

}
