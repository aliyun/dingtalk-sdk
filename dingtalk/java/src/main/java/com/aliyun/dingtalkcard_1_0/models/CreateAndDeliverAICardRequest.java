// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcard_1_0.models;

import com.aliyun.tea.*;

public class CreateAndDeliverAICardRequest extends TeaModel {
    @NameInMap("a2uiAnnotations")
    public java.util.List<CreateAndDeliverAICardRequestA2uiAnnotations> a2uiAnnotations;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("a2uiMessages")
    public java.util.List<String> a2uiMessages;

    @NameInMap("atAll")
    public Boolean atAll;

    @NameInMap("bizContext")
    public java.util.Map<String, String> bizContext;

    @NameInMap("callbackRouteKey")
    public String callbackRouteKey;

    /**
     * <strong>example:</strong>
     * <p>STREAM</p>
     */
    @NameInMap("callbackType")
    public String callbackType;

    @NameInMap("cardAtUserIds")
    public java.util.List<String> cardAtUserIds;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>PROCESSING</p>
     */
    @NameInMap("flowStatus")
    public String flowStatus;

    @NameInMap("imGroupOpenDeliverModel")
    public CreateAndDeliverAICardRequestImGroupOpenDeliverModel imGroupOpenDeliverModel;

    @NameInMap("imGroupOpenSpaceModel")
    public CreateAndDeliverAICardRequestImGroupOpenSpaceModel imGroupOpenSpaceModel;

    @NameInMap("imRobotOpenDeliverModel")
    public CreateAndDeliverAICardRequestImRobotOpenDeliverModel imRobotOpenDeliverModel;

    @NameInMap("imRobotOpenSpaceModel")
    public CreateAndDeliverAICardRequestImRobotOpenSpaceModel imRobotOpenSpaceModel;

    /**
     * <p>This parameter is required.</p>
     * 
     * <strong>example:</strong>
     * <p>dtv1.card//im_group.cid_example</p>
     */
    @NameInMap("openSpaceId")
    public String openSpaceId;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("outTrackId")
    public String outTrackId;

    /**
     * <strong>example:</strong>
     * <p>1.0</p>
     */
    @NameInMap("protocolVersion")
    public String protocolVersion;

    @NameInMap("summary")
    public String summary;

    @NameInMap("userId")
    public String userId;

    @NameInMap("userIdType")
    public Integer userIdType;

    public static CreateAndDeliverAICardRequest build(java.util.Map<String, ?> map) throws Exception {
        CreateAndDeliverAICardRequest self = new CreateAndDeliverAICardRequest();
        return TeaModel.build(map, self);
    }

    public CreateAndDeliverAICardRequest setA2uiAnnotations(java.util.List<CreateAndDeliverAICardRequestA2uiAnnotations> a2uiAnnotations) {
        this.a2uiAnnotations = a2uiAnnotations;
        return this;
    }
    public java.util.List<CreateAndDeliverAICardRequestA2uiAnnotations> getA2uiAnnotations() {
        return this.a2uiAnnotations;
    }

    public CreateAndDeliverAICardRequest setA2uiMessages(java.util.List<String> a2uiMessages) {
        this.a2uiMessages = a2uiMessages;
        return this;
    }
    public java.util.List<String> getA2uiMessages() {
        return this.a2uiMessages;
    }

    public CreateAndDeliverAICardRequest setAtAll(Boolean atAll) {
        this.atAll = atAll;
        return this;
    }
    public Boolean getAtAll() {
        return this.atAll;
    }

    public CreateAndDeliverAICardRequest setBizContext(java.util.Map<String, String> bizContext) {
        this.bizContext = bizContext;
        return this;
    }
    public java.util.Map<String, String> getBizContext() {
        return this.bizContext;
    }

    public CreateAndDeliverAICardRequest setCallbackRouteKey(String callbackRouteKey) {
        this.callbackRouteKey = callbackRouteKey;
        return this;
    }
    public String getCallbackRouteKey() {
        return this.callbackRouteKey;
    }

    public CreateAndDeliverAICardRequest setCallbackType(String callbackType) {
        this.callbackType = callbackType;
        return this;
    }
    public String getCallbackType() {
        return this.callbackType;
    }

    public CreateAndDeliverAICardRequest setCardAtUserIds(java.util.List<String> cardAtUserIds) {
        this.cardAtUserIds = cardAtUserIds;
        return this;
    }
    public java.util.List<String> getCardAtUserIds() {
        return this.cardAtUserIds;
    }

    public CreateAndDeliverAICardRequest setFlowStatus(String flowStatus) {
        this.flowStatus = flowStatus;
        return this;
    }
    public String getFlowStatus() {
        return this.flowStatus;
    }

    public CreateAndDeliverAICardRequest setImGroupOpenDeliverModel(CreateAndDeliverAICardRequestImGroupOpenDeliverModel imGroupOpenDeliverModel) {
        this.imGroupOpenDeliverModel = imGroupOpenDeliverModel;
        return this;
    }
    public CreateAndDeliverAICardRequestImGroupOpenDeliverModel getImGroupOpenDeliverModel() {
        return this.imGroupOpenDeliverModel;
    }

    public CreateAndDeliverAICardRequest setImGroupOpenSpaceModel(CreateAndDeliverAICardRequestImGroupOpenSpaceModel imGroupOpenSpaceModel) {
        this.imGroupOpenSpaceModel = imGroupOpenSpaceModel;
        return this;
    }
    public CreateAndDeliverAICardRequestImGroupOpenSpaceModel getImGroupOpenSpaceModel() {
        return this.imGroupOpenSpaceModel;
    }

    public CreateAndDeliverAICardRequest setImRobotOpenDeliverModel(CreateAndDeliverAICardRequestImRobotOpenDeliverModel imRobotOpenDeliverModel) {
        this.imRobotOpenDeliverModel = imRobotOpenDeliverModel;
        return this;
    }
    public CreateAndDeliverAICardRequestImRobotOpenDeliverModel getImRobotOpenDeliverModel() {
        return this.imRobotOpenDeliverModel;
    }

    public CreateAndDeliverAICardRequest setImRobotOpenSpaceModel(CreateAndDeliverAICardRequestImRobotOpenSpaceModel imRobotOpenSpaceModel) {
        this.imRobotOpenSpaceModel = imRobotOpenSpaceModel;
        return this;
    }
    public CreateAndDeliverAICardRequestImRobotOpenSpaceModel getImRobotOpenSpaceModel() {
        return this.imRobotOpenSpaceModel;
    }

    public CreateAndDeliverAICardRequest setOpenSpaceId(String openSpaceId) {
        this.openSpaceId = openSpaceId;
        return this;
    }
    public String getOpenSpaceId() {
        return this.openSpaceId;
    }

    public CreateAndDeliverAICardRequest setOutTrackId(String outTrackId) {
        this.outTrackId = outTrackId;
        return this;
    }
    public String getOutTrackId() {
        return this.outTrackId;
    }

    public CreateAndDeliverAICardRequest setProtocolVersion(String protocolVersion) {
        this.protocolVersion = protocolVersion;
        return this;
    }
    public String getProtocolVersion() {
        return this.protocolVersion;
    }

    public CreateAndDeliverAICardRequest setSummary(String summary) {
        this.summary = summary;
        return this;
    }
    public String getSummary() {
        return this.summary;
    }

    public CreateAndDeliverAICardRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

    public CreateAndDeliverAICardRequest setUserIdType(Integer userIdType) {
        this.userIdType = userIdType;
        return this;
    }
    public Integer getUserIdType() {
        return this.userIdType;
    }

    public static class CreateAndDeliverAICardRequestA2uiAnnotations extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("componentId")
        public String componentId;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("surfaceId")
        public String surfaceId;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("type")
        public String type;

        public static CreateAndDeliverAICardRequestA2uiAnnotations build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestA2uiAnnotations self = new CreateAndDeliverAICardRequestA2uiAnnotations();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestA2uiAnnotations setComponentId(String componentId) {
            this.componentId = componentId;
            return this;
        }
        public String getComponentId() {
            return this.componentId;
        }

        public CreateAndDeliverAICardRequestA2uiAnnotations setSurfaceId(String surfaceId) {
            this.surfaceId = surfaceId;
            return this;
        }
        public String getSurfaceId() {
            return this.surfaceId;
        }

        public CreateAndDeliverAICardRequestA2uiAnnotations setType(String type) {
            this.type = type;
            return this;
        }
        public String getType() {
            return this.type;
        }

    }

    public static class CreateAndDeliverAICardRequestImGroupOpenDeliverModel extends TeaModel {
        @NameInMap("atUserIds")
        public java.util.Map<String, String> atUserIds;

        @NameInMap("extension")
        public java.util.Map<String, String> extension;

        @NameInMap("recipients")
        public java.util.List<String> recipients;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("robotCode")
        public String robotCode;

        public static CreateAndDeliverAICardRequestImGroupOpenDeliverModel build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImGroupOpenDeliverModel self = new CreateAndDeliverAICardRequestImGroupOpenDeliverModel();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImGroupOpenDeliverModel setAtUserIds(java.util.Map<String, String> atUserIds) {
            this.atUserIds = atUserIds;
            return this;
        }
        public java.util.Map<String, String> getAtUserIds() {
            return this.atUserIds;
        }

        public CreateAndDeliverAICardRequestImGroupOpenDeliverModel setExtension(java.util.Map<String, String> extension) {
            this.extension = extension;
            return this;
        }
        public java.util.Map<String, String> getExtension() {
            return this.extension;
        }

        public CreateAndDeliverAICardRequestImGroupOpenDeliverModel setRecipients(java.util.List<String> recipients) {
            this.recipients = recipients;
            return this;
        }
        public java.util.List<String> getRecipients() {
            return this.recipients;
        }

        public CreateAndDeliverAICardRequestImGroupOpenDeliverModel setRobotCode(String robotCode) {
            this.robotCode = robotCode;
            return this;
        }
        public String getRobotCode() {
            return this.robotCode;
        }

    }

    public static class CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification extends TeaModel {
        @NameInMap("alertContent")
        public String alertContent;

        @NameInMap("notificationOff")
        public Boolean notificationOff;

        public static CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification self = new CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification setAlertContent(String alertContent) {
            this.alertContent = alertContent;
            return this;
        }
        public String getAlertContent() {
            return this.alertContent;
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification setNotificationOff(Boolean notificationOff) {
            this.notificationOff = notificationOff;
            return this;
        }
        public Boolean getNotificationOff() {
            return this.notificationOff;
        }

    }

    public static class CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport extends TeaModel {
        @NameInMap("searchDesc")
        public String searchDesc;

        @NameInMap("searchIcon")
        public String searchIcon;

        @NameInMap("searchTypeName")
        public String searchTypeName;

        public static CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport self = new CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport setSearchDesc(String searchDesc) {
            this.searchDesc = searchDesc;
            return this;
        }
        public String getSearchDesc() {
            return this.searchDesc;
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport setSearchIcon(String searchIcon) {
            this.searchIcon = searchIcon;
            return this;
        }
        public String getSearchIcon() {
            return this.searchIcon;
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport setSearchTypeName(String searchTypeName) {
            this.searchTypeName = searchTypeName;
            return this;
        }
        public String getSearchTypeName() {
            return this.searchTypeName;
        }

    }

    public static class CreateAndDeliverAICardRequestImGroupOpenSpaceModel extends TeaModel {
        @NameInMap("lastMessageI18n")
        public java.util.Map<String, String> lastMessageI18n;

        @NameInMap("notification")
        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification notification;

        @NameInMap("searchSupport")
        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport searchSupport;

        @NameInMap("supportForward")
        public Boolean supportForward;

        public static CreateAndDeliverAICardRequestImGroupOpenSpaceModel build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImGroupOpenSpaceModel self = new CreateAndDeliverAICardRequestImGroupOpenSpaceModel();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModel setLastMessageI18n(java.util.Map<String, String> lastMessageI18n) {
            this.lastMessageI18n = lastMessageI18n;
            return this;
        }
        public java.util.Map<String, String> getLastMessageI18n() {
            return this.lastMessageI18n;
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModel setNotification(CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification notification) {
            this.notification = notification;
            return this;
        }
        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelNotification getNotification() {
            return this.notification;
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModel setSearchSupport(CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport searchSupport) {
            this.searchSupport = searchSupport;
            return this;
        }
        public CreateAndDeliverAICardRequestImGroupOpenSpaceModelSearchSupport getSearchSupport() {
            return this.searchSupport;
        }

        public CreateAndDeliverAICardRequestImGroupOpenSpaceModel setSupportForward(Boolean supportForward) {
            this.supportForward = supportForward;
            return this;
        }
        public Boolean getSupportForward() {
            return this.supportForward;
        }

    }

    public static class CreateAndDeliverAICardRequestImRobotOpenDeliverModel extends TeaModel {
        @NameInMap("atUserIds")
        public java.util.Map<String, String> atUserIds;

        @NameInMap("extension")
        public java.util.Map<String, String> extension;

        @NameInMap("recipients")
        public java.util.List<String> recipients;

        @NameInMap("robotCode")
        public String robotCode;

        public static CreateAndDeliverAICardRequestImRobotOpenDeliverModel build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImRobotOpenDeliverModel self = new CreateAndDeliverAICardRequestImRobotOpenDeliverModel();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImRobotOpenDeliverModel setAtUserIds(java.util.Map<String, String> atUserIds) {
            this.atUserIds = atUserIds;
            return this;
        }
        public java.util.Map<String, String> getAtUserIds() {
            return this.atUserIds;
        }

        public CreateAndDeliverAICardRequestImRobotOpenDeliverModel setExtension(java.util.Map<String, String> extension) {
            this.extension = extension;
            return this;
        }
        public java.util.Map<String, String> getExtension() {
            return this.extension;
        }

        public CreateAndDeliverAICardRequestImRobotOpenDeliverModel setRecipients(java.util.List<String> recipients) {
            this.recipients = recipients;
            return this;
        }
        public java.util.List<String> getRecipients() {
            return this.recipients;
        }

        public CreateAndDeliverAICardRequestImRobotOpenDeliverModel setRobotCode(String robotCode) {
            this.robotCode = robotCode;
            return this;
        }
        public String getRobotCode() {
            return this.robotCode;
        }

    }

    public static class CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification extends TeaModel {
        @NameInMap("alertContent")
        public String alertContent;

        @NameInMap("notificationOff")
        public Boolean notificationOff;

        public static CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification self = new CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification setAlertContent(String alertContent) {
            this.alertContent = alertContent;
            return this;
        }
        public String getAlertContent() {
            return this.alertContent;
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification setNotificationOff(Boolean notificationOff) {
            this.notificationOff = notificationOff;
            return this;
        }
        public Boolean getNotificationOff() {
            return this.notificationOff;
        }

    }

    public static class CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport extends TeaModel {
        @NameInMap("searchDesc")
        public String searchDesc;

        @NameInMap("searchIcon")
        public String searchIcon;

        @NameInMap("searchTypeName")
        public String searchTypeName;

        public static CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport self = new CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport setSearchDesc(String searchDesc) {
            this.searchDesc = searchDesc;
            return this;
        }
        public String getSearchDesc() {
            return this.searchDesc;
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport setSearchIcon(String searchIcon) {
            this.searchIcon = searchIcon;
            return this;
        }
        public String getSearchIcon() {
            return this.searchIcon;
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport setSearchTypeName(String searchTypeName) {
            this.searchTypeName = searchTypeName;
            return this;
        }
        public String getSearchTypeName() {
            return this.searchTypeName;
        }

    }

    public static class CreateAndDeliverAICardRequestImRobotOpenSpaceModel extends TeaModel {
        @NameInMap("lastMessageI18n")
        public java.util.Map<String, String> lastMessageI18n;

        @NameInMap("notification")
        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification notification;

        @NameInMap("searchSupport")
        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport searchSupport;

        @NameInMap("supportForward")
        public Boolean supportForward;

        public static CreateAndDeliverAICardRequestImRobotOpenSpaceModel build(java.util.Map<String, ?> map) throws Exception {
            CreateAndDeliverAICardRequestImRobotOpenSpaceModel self = new CreateAndDeliverAICardRequestImRobotOpenSpaceModel();
            return TeaModel.build(map, self);
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModel setLastMessageI18n(java.util.Map<String, String> lastMessageI18n) {
            this.lastMessageI18n = lastMessageI18n;
            return this;
        }
        public java.util.Map<String, String> getLastMessageI18n() {
            return this.lastMessageI18n;
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModel setNotification(CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification notification) {
            this.notification = notification;
            return this;
        }
        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelNotification getNotification() {
            return this.notification;
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModel setSearchSupport(CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport searchSupport) {
            this.searchSupport = searchSupport;
            return this;
        }
        public CreateAndDeliverAICardRequestImRobotOpenSpaceModelSearchSupport getSearchSupport() {
            return this.searchSupport;
        }

        public CreateAndDeliverAICardRequestImRobotOpenSpaceModel setSupportForward(Boolean supportForward) {
            this.supportForward = supportForward;
            return this;
        }
        public Boolean getSupportForward() {
            return this.supportForward;
        }

    }

}
