<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models;

use AlibabaCloud\Tea\Model;

class FileUploadCallbackRequest extends Model
{
    /**
     * @var string
     */
    public $businessType;

    /**
     * @description This parameter is required.
     *
     * @example example.txt
     *
     * @var string
     */
    public $fileName;

    /**
     * @var int
     */
    public $fileSize;

    /**
     * @var string
     */
    public $fileSource;

    /**
     * @var string
     */
    public $formUuid;

    /**
     * @var string
     */
    public $language;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $objectName;

    /**
     * @var string
     */
    public $procInstId;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $systemToken;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $uploadToken;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $userId;
    protected $_name = [
        'businessType' => 'businessType',
        'fileName' => 'fileName',
        'fileSize' => 'fileSize',
        'fileSource' => 'fileSource',
        'formUuid' => 'formUuid',
        'language' => 'language',
        'objectName' => 'objectName',
        'procInstId' => 'procInstId',
        'systemToken' => 'systemToken',
        'uploadToken' => 'uploadToken',
        'userId' => 'userId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->businessType) {
            $res['businessType'] = $this->businessType;
        }
        if (null !== $this->fileName) {
            $res['fileName'] = $this->fileName;
        }
        if (null !== $this->fileSize) {
            $res['fileSize'] = $this->fileSize;
        }
        if (null !== $this->fileSource) {
            $res['fileSource'] = $this->fileSource;
        }
        if (null !== $this->formUuid) {
            $res['formUuid'] = $this->formUuid;
        }
        if (null !== $this->language) {
            $res['language'] = $this->language;
        }
        if (null !== $this->objectName) {
            $res['objectName'] = $this->objectName;
        }
        if (null !== $this->procInstId) {
            $res['procInstId'] = $this->procInstId;
        }
        if (null !== $this->systemToken) {
            $res['systemToken'] = $this->systemToken;
        }
        if (null !== $this->uploadToken) {
            $res['uploadToken'] = $this->uploadToken;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return FileUploadCallbackRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['businessType'])) {
            $model->businessType = $map['businessType'];
        }
        if (isset($map['fileName'])) {
            $model->fileName = $map['fileName'];
        }
        if (isset($map['fileSize'])) {
            $model->fileSize = $map['fileSize'];
        }
        if (isset($map['fileSource'])) {
            $model->fileSource = $map['fileSource'];
        }
        if (isset($map['formUuid'])) {
            $model->formUuid = $map['formUuid'];
        }
        if (isset($map['language'])) {
            $model->language = $map['language'];
        }
        if (isset($map['objectName'])) {
            $model->objectName = $map['objectName'];
        }
        if (isset($map['procInstId'])) {
            $model->procInstId = $map['procInstId'];
        }
        if (isset($map['systemToken'])) {
            $model->systemToken = $map['systemToken'];
        }
        if (isset($map['uploadToken'])) {
            $model->uploadToken = $map['uploadToken'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }

        return $model;
    }
}
