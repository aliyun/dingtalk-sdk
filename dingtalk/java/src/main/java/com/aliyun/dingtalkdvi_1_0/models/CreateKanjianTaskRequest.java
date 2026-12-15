// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class CreateKanjianTaskRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("adminUserIds")
    public java.util.List<String> adminUserIds;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>check shelf and price tags</p>
     */
    @NameInMap("description")
    public String description;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("executorUserIds")
    public java.util.List<String> executorUserIds;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>aily-check</p>
     */
    @NameInMap("name")
    public String name;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>manager1234</p>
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
    public java.util.List<CreateKanjianTaskRequestReportFields> reportFields;

    @NameInMap("subTasks")
    public java.util.List<CreateKanjianTaskRequestSubTasks> subTasks;

    public static CreateKanjianTaskRequest build(java.util.Map<String, ?> map) throws Exception {
        CreateKanjianTaskRequest self = new CreateKanjianTaskRequest();
        return TeaModel.build(map, self);
    }

    public CreateKanjianTaskRequest setAdminUserIds(java.util.List<String> adminUserIds) {
        this.adminUserIds = adminUserIds;
        return this;
    }
    public java.util.List<String> getAdminUserIds() {
        return this.adminUserIds;
    }

    public CreateKanjianTaskRequest setDescription(String description) {
        this.description = description;
        return this;
    }
    public String getDescription() {
        return this.description;
    }

    public CreateKanjianTaskRequest setExecutorUserIds(java.util.List<String> executorUserIds) {
        this.executorUserIds = executorUserIds;
        return this;
    }
    public java.util.List<String> getExecutorUserIds() {
        return this.executorUserIds;
    }

    public CreateKanjianTaskRequest setName(String name) {
        this.name = name;
        return this;
    }
    public String getName() {
        return this.name;
    }

    public CreateKanjianTaskRequest setOperatorUserId(String operatorUserId) {
        this.operatorUserId = operatorUserId;
        return this;
    }
    public String getOperatorUserId() {
        return this.operatorUserId;
    }

    public CreateKanjianTaskRequest setReportContent(String reportContent) {
        this.reportContent = reportContent;
        return this;
    }
    public String getReportContent() {
        return this.reportContent;
    }

    public CreateKanjianTaskRequest setReportFields(java.util.List<CreateKanjianTaskRequestReportFields> reportFields) {
        this.reportFields = reportFields;
        return this;
    }
    public java.util.List<CreateKanjianTaskRequestReportFields> getReportFields() {
        return this.reportFields;
    }

    public CreateKanjianTaskRequest setSubTasks(java.util.List<CreateKanjianTaskRequestSubTasks> subTasks) {
        this.subTasks = subTasks;
        return this;
    }
    public java.util.List<CreateKanjianTaskRequestSubTasks> getSubTasks() {
        return this.subTasks;
    }

    public static class CreateKanjianTaskRequestReportFieldsOptions extends TeaModel {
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

        public static CreateKanjianTaskRequestReportFieldsOptions build(java.util.Map<String, ?> map) throws Exception {
            CreateKanjianTaskRequestReportFieldsOptions self = new CreateKanjianTaskRequestReportFieldsOptions();
            return TeaModel.build(map, self);
        }

        public CreateKanjianTaskRequestReportFieldsOptions setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public CreateKanjianTaskRequestReportFieldsOptions setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

    }

    public static class CreateKanjianTaskRequestReportFields extends TeaModel {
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
        public java.util.List<CreateKanjianTaskRequestReportFieldsOptions> options;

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

        public static CreateKanjianTaskRequestReportFields build(java.util.Map<String, ?> map) throws Exception {
            CreateKanjianTaskRequestReportFields self = new CreateKanjianTaskRequestReportFields();
            return TeaModel.build(map, self);
        }

        public CreateKanjianTaskRequestReportFields setId(String id) {
            this.id = id;
            return this;
        }
        public String getId() {
            return this.id;
        }

        public CreateKanjianTaskRequestReportFields setLabel(String label) {
            this.label = label;
            return this;
        }
        public String getLabel() {
            return this.label;
        }

        public CreateKanjianTaskRequestReportFields setListVisible(Boolean listVisible) {
            this.listVisible = listVisible;
            return this;
        }
        public Boolean getListVisible() {
            return this.listVisible;
        }

        public CreateKanjianTaskRequestReportFields setOptions(java.util.List<CreateKanjianTaskRequestReportFieldsOptions> options) {
            this.options = options;
            return this;
        }
        public java.util.List<CreateKanjianTaskRequestReportFieldsOptions> getOptions() {
            return this.options;
        }

        public CreateKanjianTaskRequestReportFields setRequirement(String requirement) {
            this.requirement = requirement;
            return this;
        }
        public String getRequirement() {
            return this.requirement;
        }

        public CreateKanjianTaskRequestReportFields setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class CreateKanjianTaskRequestSubTasks extends TeaModel {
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
         * <p>subTask0001</p>
         */
        @NameInMap("taskId")
        public String taskId;

        public static CreateKanjianTaskRequestSubTasks build(java.util.Map<String, ?> map) throws Exception {
            CreateKanjianTaskRequestSubTasks self = new CreateKanjianTaskRequestSubTasks();
            return TeaModel.build(map, self);
        }

        public CreateKanjianTaskRequestSubTasks setInstruction(String instruction) {
            this.instruction = instruction;
            return this;
        }
        public String getInstruction() {
            return this.instruction;
        }

        public CreateKanjianTaskRequestSubTasks setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public CreateKanjianTaskRequestSubTasks setTaskId(String taskId) {
            this.taskId = taskId;
            return this;
        }
        public String getTaskId() {
            return this.taskId;
        }

    }

}
