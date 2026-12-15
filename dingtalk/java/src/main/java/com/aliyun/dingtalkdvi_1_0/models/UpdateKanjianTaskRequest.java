// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class UpdateKanjianTaskRequest extends TeaModel {
    @NameInMap("adminUserIds")
    public java.util.List<String> adminUserIds;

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
     * <p>daily-check-v2</p>
     */
    @NameInMap("name")
    public String name;

    /**
     * <strong>example:</strong>
     * <p>&quot;operatorUserId&quot;: &quot;manager1234&quot;,</p>
     */
    @NameInMap("operatorUserId")
    public String operatorUserId;

    /**
     * <strong>example:</strong>
     * <p>summarize issues</p>
     */
    @NameInMap("reportContent")
    public String reportContent;

    @NameInMap("reportFields")
    public java.util.List<UpdateKanjianTaskRequestReportFields> reportFields;

    @NameInMap("subTasks")
    public java.util.List<UpdateKanjianTaskRequestSubTasks> subTasks;

    /**
     * <strong>example:</strong>
     * <p>task0001</p>
     */
    @NameInMap("taskId")
    public String taskId;

    public static UpdateKanjianTaskRequest build(java.util.Map<String, ?> map) throws Exception {
        UpdateKanjianTaskRequest self = new UpdateKanjianTaskRequest();
        return TeaModel.build(map, self);
    }

    public UpdateKanjianTaskRequest setAdminUserIds(java.util.List<String> adminUserIds) {
        this.adminUserIds = adminUserIds;
        return this;
    }
    public java.util.List<String> getAdminUserIds() {
        return this.adminUserIds;
    }

    public UpdateKanjianTaskRequest setDescription(String description) {
        this.description = description;
        return this;
    }
    public String getDescription() {
        return this.description;
    }

    public UpdateKanjianTaskRequest setExecutorUserIds(java.util.List<String> executorUserIds) {
        this.executorUserIds = executorUserIds;
        return this;
    }
    public java.util.List<String> getExecutorUserIds() {
        return this.executorUserIds;
    }

    public UpdateKanjianTaskRequest setName(String name) {
        this.name = name;
        return this;
    }
    public String getName() {
        return this.name;
    }

    public UpdateKanjianTaskRequest setOperatorUserId(String operatorUserId) {
        this.operatorUserId = operatorUserId;
        return this;
    }
    public String getOperatorUserId() {
        return this.operatorUserId;
    }

    public UpdateKanjianTaskRequest setReportContent(String reportContent) {
        this.reportContent = reportContent;
        return this;
    }
    public String getReportContent() {
        return this.reportContent;
    }

    public UpdateKanjianTaskRequest setReportFields(java.util.List<UpdateKanjianTaskRequestReportFields> reportFields) {
        this.reportFields = reportFields;
        return this;
    }
    public java.util.List<UpdateKanjianTaskRequestReportFields> getReportFields() {
        return this.reportFields;
    }

    public UpdateKanjianTaskRequest setSubTasks(java.util.List<UpdateKanjianTaskRequestSubTasks> subTasks) {
        this.subTasks = subTasks;
        return this;
    }
    public java.util.List<UpdateKanjianTaskRequestSubTasks> getSubTasks() {
        return this.subTasks;
    }

    public UpdateKanjianTaskRequest setTaskId(String taskId) {
        this.taskId = taskId;
        return this;
    }
    public String getTaskId() {
        return this.taskId;
    }

    public static class UpdateKanjianTaskRequestReportFieldsOptions extends TeaModel {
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

        public static UpdateKanjianTaskRequestReportFieldsOptions build(java.util.Map<String, ?> map) throws Exception {
            UpdateKanjianTaskRequestReportFieldsOptions self = new UpdateKanjianTaskRequestReportFieldsOptions();
            return TeaModel.build(map, self);
        }

        public UpdateKanjianTaskRequestReportFieldsOptions setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public UpdateKanjianTaskRequestReportFieldsOptions setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

    }

    public static class UpdateKanjianTaskRequestReportFields extends TeaModel {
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
        public java.util.List<UpdateKanjianTaskRequestReportFieldsOptions> options;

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

        public static UpdateKanjianTaskRequestReportFields build(java.util.Map<String, ?> map) throws Exception {
            UpdateKanjianTaskRequestReportFields self = new UpdateKanjianTaskRequestReportFields();
            return TeaModel.build(map, self);
        }

        public UpdateKanjianTaskRequestReportFields setId(String id) {
            this.id = id;
            return this;
        }
        public String getId() {
            return this.id;
        }

        public UpdateKanjianTaskRequestReportFields setLabel(String label) {
            this.label = label;
            return this;
        }
        public String getLabel() {
            return this.label;
        }

        public UpdateKanjianTaskRequestReportFields setListVisible(Boolean listVisible) {
            this.listVisible = listVisible;
            return this;
        }
        public Boolean getListVisible() {
            return this.listVisible;
        }

        public UpdateKanjianTaskRequestReportFields setOptions(java.util.List<UpdateKanjianTaskRequestReportFieldsOptions> options) {
            this.options = options;
            return this;
        }
        public java.util.List<UpdateKanjianTaskRequestReportFieldsOptions> getOptions() {
            return this.options;
        }

        public UpdateKanjianTaskRequestReportFields setRequirement(String requirement) {
            this.requirement = requirement;
            return this;
        }
        public String getRequirement() {
            return this.requirement;
        }

        public UpdateKanjianTaskRequestReportFields setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class UpdateKanjianTaskRequestSubTasks extends TeaModel {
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

        /**
         * <strong>example:</strong>
         * <p>item0001</p>
         */
        @NameInMap("taskId")
        public String taskId;

        public static UpdateKanjianTaskRequestSubTasks build(java.util.Map<String, ?> map) throws Exception {
            UpdateKanjianTaskRequestSubTasks self = new UpdateKanjianTaskRequestSubTasks();
            return TeaModel.build(map, self);
        }

        public UpdateKanjianTaskRequestSubTasks setInstruction(String instruction) {
            this.instruction = instruction;
            return this;
        }
        public String getInstruction() {
            return this.instruction;
        }

        public UpdateKanjianTaskRequestSubTasks setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public UpdateKanjianTaskRequestSubTasks setTaskId(String taskId) {
            this.taskId = taskId;
            return this;
        }
        public String getTaskId() {
            return this.taskId;
        }

    }

}
