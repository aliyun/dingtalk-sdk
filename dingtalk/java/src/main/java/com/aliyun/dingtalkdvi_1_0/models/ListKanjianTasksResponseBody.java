// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianTasksResponseBody extends TeaModel {
    @NameInMap("result")
    public ListKanjianTasksResponseBodyResult result;

    public static ListKanjianTasksResponseBody build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianTasksResponseBody self = new ListKanjianTasksResponseBody();
        return TeaModel.build(map, self);
    }

    public ListKanjianTasksResponseBody setResult(ListKanjianTasksResponseBodyResult result) {
        this.result = result;
        return this;
    }
    public ListKanjianTasksResponseBodyResult getResult() {
        return this.result;
    }

    public static class ListKanjianTasksResponseBodyResultItemsReportFieldsOptions extends TeaModel {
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

        public static ListKanjianTasksResponseBodyResultItemsReportFieldsOptions build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianTasksResponseBodyResultItemsReportFieldsOptions self = new ListKanjianTasksResponseBodyResultItemsReportFieldsOptions();
            return TeaModel.build(map, self);
        }

        public ListKanjianTasksResponseBodyResultItemsReportFieldsOptions setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public ListKanjianTasksResponseBodyResultItemsReportFieldsOptions setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

    }

    public static class ListKanjianTasksResponseBodyResultItemsReportFields extends TeaModel {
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
        public java.util.List<ListKanjianTasksResponseBodyResultItemsReportFieldsOptions> options;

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

        public static ListKanjianTasksResponseBodyResultItemsReportFields build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianTasksResponseBodyResultItemsReportFields self = new ListKanjianTasksResponseBodyResultItemsReportFields();
            return TeaModel.build(map, self);
        }

        public ListKanjianTasksResponseBodyResultItemsReportFields setId(String id) {
            this.id = id;
            return this;
        }
        public String getId() {
            return this.id;
        }

        public ListKanjianTasksResponseBodyResultItemsReportFields setLabel(String label) {
            this.label = label;
            return this;
        }
        public String getLabel() {
            return this.label;
        }

        public ListKanjianTasksResponseBodyResultItemsReportFields setListVisible(Boolean listVisible) {
            this.listVisible = listVisible;
            return this;
        }
        public Boolean getListVisible() {
            return this.listVisible;
        }

        public ListKanjianTasksResponseBodyResultItemsReportFields setOptions(java.util.List<ListKanjianTasksResponseBodyResultItemsReportFieldsOptions> options) {
            this.options = options;
            return this;
        }
        public java.util.List<ListKanjianTasksResponseBodyResultItemsReportFieldsOptions> getOptions() {
            return this.options;
        }

        public ListKanjianTasksResponseBodyResultItemsReportFields setRequirement(String requirement) {
            this.requirement = requirement;
            return this;
        }
        public String getRequirement() {
            return this.requirement;
        }

        public ListKanjianTasksResponseBodyResultItemsReportFields setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class ListKanjianTasksResponseBodyResultItemsSubTasks extends TeaModel {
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

        public static ListKanjianTasksResponseBodyResultItemsSubTasks build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianTasksResponseBodyResultItemsSubTasks self = new ListKanjianTasksResponseBodyResultItemsSubTasks();
            return TeaModel.build(map, self);
        }

        public ListKanjianTasksResponseBodyResultItemsSubTasks setInstruction(String instruction) {
            this.instruction = instruction;
            return this;
        }
        public String getInstruction() {
            return this.instruction;
        }

        public ListKanjianTasksResponseBodyResultItemsSubTasks setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public ListKanjianTasksResponseBodyResultItemsSubTasks setOptions(java.util.List<String> options) {
            this.options = options;
            return this;
        }
        public java.util.List<String> getOptions() {
            return this.options;
        }

        public ListKanjianTasksResponseBodyResultItemsSubTasks setTaskId(String taskId) {
            this.taskId = taskId;
            return this;
        }
        public String getTaskId() {
            return this.taskId;
        }

        public ListKanjianTasksResponseBodyResultItemsSubTasks setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class ListKanjianTasksResponseBodyResultItems extends TeaModel {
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
        public java.util.List<ListKanjianTasksResponseBodyResultItemsReportFields> reportFields;

        /**
         * <strong>example:</strong>
         * <p>RUNNING</p>
         */
        @NameInMap("status")
        public String status;

        @NameInMap("subTasks")
        public java.util.List<ListKanjianTasksResponseBodyResultItemsSubTasks> subTasks;

        /**
         * <strong>example:</strong>
         * <p>task0001</p>
         */
        @NameInMap("taskId")
        public String taskId;

        public static ListKanjianTasksResponseBodyResultItems build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianTasksResponseBodyResultItems self = new ListKanjianTasksResponseBodyResultItems();
            return TeaModel.build(map, self);
        }

        public ListKanjianTasksResponseBodyResultItems setAdminUserIds(java.util.List<String> adminUserIds) {
            this.adminUserIds = adminUserIds;
            return this;
        }
        public java.util.List<String> getAdminUserIds() {
            return this.adminUserIds;
        }

        public ListKanjianTasksResponseBodyResultItems setCreatorUserId(String creatorUserId) {
            this.creatorUserId = creatorUserId;
            return this;
        }
        public String getCreatorUserId() {
            return this.creatorUserId;
        }

        public ListKanjianTasksResponseBodyResultItems setDescription(String description) {
            this.description = description;
            return this;
        }
        public String getDescription() {
            return this.description;
        }

        public ListKanjianTasksResponseBodyResultItems setExecutorUserIds(java.util.List<String> executorUserIds) {
            this.executorUserIds = executorUserIds;
            return this;
        }
        public java.util.List<String> getExecutorUserIds() {
            return this.executorUserIds;
        }

        public ListKanjianTasksResponseBodyResultItems setGmtCreation(Long gmtCreation) {
            this.gmtCreation = gmtCreation;
            return this;
        }
        public Long getGmtCreation() {
            return this.gmtCreation;
        }

        public ListKanjianTasksResponseBodyResultItems setGmtModification(Long gmtModification) {
            this.gmtModification = gmtModification;
            return this;
        }
        public Long getGmtModification() {
            return this.gmtModification;
        }

        public ListKanjianTasksResponseBodyResultItems setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public ListKanjianTasksResponseBodyResultItems setReportContent(String reportContent) {
            this.reportContent = reportContent;
            return this;
        }
        public String getReportContent() {
            return this.reportContent;
        }

        public ListKanjianTasksResponseBodyResultItems setReportFields(java.util.List<ListKanjianTasksResponseBodyResultItemsReportFields> reportFields) {
            this.reportFields = reportFields;
            return this;
        }
        public java.util.List<ListKanjianTasksResponseBodyResultItemsReportFields> getReportFields() {
            return this.reportFields;
        }

        public ListKanjianTasksResponseBodyResultItems setStatus(String status) {
            this.status = status;
            return this;
        }
        public String getStatus() {
            return this.status;
        }

        public ListKanjianTasksResponseBodyResultItems setSubTasks(java.util.List<ListKanjianTasksResponseBodyResultItemsSubTasks> subTasks) {
            this.subTasks = subTasks;
            return this;
        }
        public java.util.List<ListKanjianTasksResponseBodyResultItemsSubTasks> getSubTasks() {
            return this.subTasks;
        }

        public ListKanjianTasksResponseBodyResultItems setTaskId(String taskId) {
            this.taskId = taskId;
            return this;
        }
        public String getTaskId() {
            return this.taskId;
        }

    }

    public static class ListKanjianTasksResponseBodyResult extends TeaModel {
        @NameInMap("hasMore")
        public Boolean hasMore;

        @NameInMap("items")
        public java.util.List<ListKanjianTasksResponseBodyResultItems> items;

        /**
         * <strong>example:</strong>
         * <p>aWQ6MTAw</p>
         */
        @NameInMap("nextCursor")
        public String nextCursor;

        public static ListKanjianTasksResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            ListKanjianTasksResponseBodyResult self = new ListKanjianTasksResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public ListKanjianTasksResponseBodyResult setHasMore(Boolean hasMore) {
            this.hasMore = hasMore;
            return this;
        }
        public Boolean getHasMore() {
            return this.hasMore;
        }

        public ListKanjianTasksResponseBodyResult setItems(java.util.List<ListKanjianTasksResponseBodyResultItems> items) {
            this.items = items;
            return this;
        }
        public java.util.List<ListKanjianTasksResponseBodyResultItems> getItems() {
            return this.items;
        }

        public ListKanjianTasksResponseBodyResult setNextCursor(String nextCursor) {
            this.nextCursor = nextCursor;
            return this;
        }
        public String getNextCursor() {
            return this.nextCursor;
        }

    }

}
